"""Bounded retry for private-records fetches; scripted opener, mocked clock and sleep."""

import contextlib
import email.message
import io
import json
import os
from pathlib import Path
import socket
import tempfile
import unittest
from unittest.mock import patch
from urllib import error

from scripts import frozen_pareto_results as frozen
from scripts import frozen_pareto_results_v2 as lookup
from tests.test_frozen_pareto_results import RecordsFixture

ROOT = Path(__file__).resolve().parents[1]
URL = "https://api.github.com/repos/owner/records/releases/assets/7?token=never-logged"
TOKEN = "fixture-secret-token"


def headers(**values):
    message = email.message.Message()
    for name, value in values.items():
        message[name.replace("_", "-")] = str(value)
    return message


def http_error(status, *, body=b"", url=URL, **header_values):
    return error.HTTPError(url, status, "status", headers(**header_values), io.BytesIO(body))


class Response:
    def __init__(self, body, **header_values):
        self.body, self.headers = io.BytesIO(body), headers(**header_values)

    def read(self, size=-1):
        return self.body.read(size)

    def __enter__(self):
        return self

    def __exit__(self, *_):
        return False


class Script:
    """Each open() pops the next scripted outcome: an exception to raise or a Response."""

    def __init__(self, *outcomes):
        self.outcomes, self.calls = list(outcomes), 0

    def open(self, req, timeout):
        self.calls += 1
        self.timeout = timeout
        assert req.get_header("Authorization") == f"Bearer {TOKEN}"
        outcome = self.outcomes.pop(0)
        if isinstance(outcome, BaseException):
            raise outcome
        return outcome


class RetryTests(unittest.TestCase):
    def run_script(self, *outcomes, maximum=1024, now=1_000_000.0):
        script = Script(*outcomes)
        sleeps, log = [], io.StringIO()
        with patch.object(frozen, "_opener", return_value=script), \
                patch.object(frozen, "_sleep", sleeps.append), \
                patch.object(frozen, "_now", return_value=now), \
                patch.object(frozen, "_random", return_value=0.5), \
                contextlib.redirect_stderr(log):
            try:
                result = frozen._read_url(URL, TOKEN, maximum=maximum)
            except frozen.FrozenResultError as failure:
                result = failure
        self.assertNotIn(TOKEN, log.getvalue())
        self.assertNotIn("never-logged", log.getvalue())
        self.assertNotIn("/repos/", log.getvalue())
        return result, script, sleeps, log.getvalue()

    def test_transient_503_then_success(self):
        result, script, sleeps, log = self.run_script(
            http_error(503, body=b"Egress is over the account limit"), Response(b"ok"))
        self.assertEqual(result, b"ok")
        self.assertEqual((script.calls, sleeps), (2, [2.0]))
        self.assertIn("attempt 1/6 to api.github.com failed (HTTP 503); retrying in 2.0 s", log)

    def test_network_errors_and_timeouts_are_retried_with_backoff(self):
        result, script, sleeps, _ = self.run_script(
            error.URLError("reset"), ConnectionResetError(), socket.timeout(), Response(b"ok"))
        self.assertEqual(result, b"ok")
        self.assertEqual(sleeps, [2.0, 4.0, 8.0])

    def test_429_honours_retry_after_capped(self):
        result, _, sleeps, _ = self.run_script(http_error(429, Retry_After="7"), Response(b"ok"))
        self.assertEqual((result, sleeps), (b"ok", [7.0]))
        result, _, sleeps, _ = self.run_script(http_error(429, Retry_After="3600"), Response(b"ok"))
        self.assertEqual((result, sleeps), (b"ok", [frozen.MAX_RETRY_WAIT_SECONDS]))

    def test_rate_limited_403_is_retried(self):
        reset = http_error(403, x_ratelimit_remaining=0, x_ratelimit_reset=1_000_012)
        secondary = http_error(403, body=b'{"message":"You have exceeded a secondary rate limit."}')
        result, script, sleeps, _ = self.run_script(reset, secondary, Response(b"ok"))
        self.assertEqual(result, b"ok")
        self.assertEqual(script.calls, 3)
        self.assertEqual(sleeps, [12.0, 4.0])

    def test_401_404_and_plain_403_are_not_retried(self):
        for status, body in ((401, b"Bad credentials"), (404, b"Not Found"), (403, b"Resource not accessible")):
            with self.subTest(status=status):
                result, script, sleeps, log = self.run_script(http_error(status, body=body), Response(b"ok"))
                self.assertIsInstance(result, frozen.FrozenResultError)
                self.assertIn(f"HTTP {status}", str(result))
                self.assertEqual((script.calls, sleeps), (1, []))
                self.assertIn("not retryable", log)

    def test_exhaustion_fails_closed_after_six_attempts(self):
        result, script, sleeps, log = self.run_script(*[http_error(502)] * 6)
        self.assertIsInstance(result, frozen.FrozenResultError)
        self.assertEqual(script.calls, 6)
        self.assertEqual(sleeps, [2.0, 4.0, 8.0, 16.0, 32.0])
        self.assertLessEqual(sum(sleeps), frozen.MAX_TOTAL_WAIT_SECONDS)
        self.assertIn("attempt 6/6 to api.github.com failed (HTTP 502); giving up", log)

    def test_total_wait_is_bounded(self):
        result, script, sleeps, _ = self.run_script(*[http_error(503, Retry_After="60")] * 6)
        self.assertIsInstance(result, frozen.FrozenResultError)
        self.assertEqual(sleeps, [60.0, 60.0])  # A third 60 s wait would pass the 150 s budget.
        self.assertEqual(script.calls, 3)

    def test_size_limits_are_enforced_and_not_retried(self):
        for response in (Response(b"x" * 10, Content_Length=2048), Response(b"x" * 2048)):
            result, script, sleeps, _ = self.run_script(response, Response(b"ok"))
            self.assertRegex(str(result), "size limit")
            self.assertEqual((script.calls, sleeps), (1, []))

    def test_redirected_blob_failure_logs_only_the_blob_host(self):
        blob = "https://objects.githubusercontent.com/github-production-release-asset/x?sig=secret"
        result, _, _, log = self.run_script(http_error(503, url=blob), Response(b"ok"))
        self.assertEqual(result, b"ok")
        self.assertIn("to objects.githubusercontent.com failed (HTTP 503)", log)
        self.assertNotIn("sig=secret", log)


class FetchIntegrationTests(unittest.TestCase):
    def setUp(self):
        self.fixture = RecordsFixture()
        self.addCleanup(self.fixture.close)

    def test_hash_mismatch_is_not_retried(self):
        self.fixture.record = b"corrupted"
        sleeps = []
        with patch.object(frozen, "_sleep", sleeps.append), contextlib.redirect_stderr(io.StringIO()), \
                self.assertRaisesRegex(frozen.FrozenResultError, "SHA-256"):
            frozen.fetch_record(self.fixture.results, self.fixture.results["entries"][0],
                                token=self.fixture.token, api_base=self.fixture.api_base)
        self.assertEqual(sleeps, [])
        assets = [path for path, _ in self.fixture.requests if path.endswith("/releases/assets/102")]
        self.assertEqual(len(assets), 1)

    def test_every_request_kind_retries_a_transient_failure(self):
        real = frozen._read_once
        failed = set()

        def flaky(url, token, **kwargs):
            kind = url.rsplit("/", 1)[-1]
            if kind not in failed:
                failed.add(kind)
                raise http_error(503, url=url)
            return real(url, token, **kwargs)

        sleeps = []
        with patch.object(frozen, "_read_once", side_effect=flaky), patch.object(frozen, "_sleep", sleeps.append), \
                contextlib.redirect_stderr(io.StringIO()):
            record = frozen.fetch_record(self.fixture.results, self.fixture.results["entries"][0],
                                         token=self.fixture.token, api_base=self.fixture.api_base)
        self.assertEqual(record, self.fixture.record)
        self.assertEqual(failed, {"17", "101", "102"})  # release metadata, manifest, record asset
        self.assertEqual(len(sleeps), 3)


class LookupExitTests(unittest.TestCase):
    def test_exhausted_retries_exit_3_and_write_nothing(self):
        from tests.test_reorg_replay_paths import descriptor, retained
        entry = json.loads((ROOT / "pareto/frozen-results/blake3.json").read_text())["entries"][0]
        value = retained("blake3", descriptor(entry))
        script = Script(*[http_error(503)] * 6)
        with tempfile.TemporaryDirectory() as directory, \
                patch.dict(os.environ, {"YUKON_EVALUATION": value, lookup.TOKEN_ENV: TOKEN}), \
                patch.object(lookup, "ROOT", Path(directory)), \
                patch.object(frozen, "_opener", return_value=script), \
                patch.object(frozen, "_sleep", lambda _seconds: None), \
                contextlib.redirect_stderr(io.StringIO()) as log:
            code = lookup.main(["lookup", "--family", "blake3", "--record-destination",
                                str(Path(directory) / "record")])
            self.assertFalse((Path(directory) / "record").exists())
            self.assertFalse((Path(directory) / "pareto/.yukon/scores/blake3.json").exists())
        self.assertEqual(code, 3)
        self.assertEqual(script.calls, 6)
        self.assertIn("Frozen Pareto result failure: private records fetch failed (HTTP 503)", log.getvalue())
        self.assertNotIn(TOKEN, log.getvalue())


if __name__ == "__main__":
    unittest.main()
