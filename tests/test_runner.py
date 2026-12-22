import json
import threading
import unittest
import urllib.error
import urllib.request
from pathlib import Path
from unittest.mock import patch

import runner


class RunnerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = runner.ThreadingHTTPServer(("127.0.0.1", 0), runner.Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base_url = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=2)

    def test_serves_page_and_required_static_assets(self):
        for path, expected_type in (
            ("/", "text/html"),
            ("/styles.css?v=20261222", "text/css"),
            ("/platform-features.js", "text/javascript"),
            ("/platform-enhancements.js", "text/javascript"),
        ):
            with self.subTest(path=path):
                with urllib.request.urlopen(self.base_url + path) as response:
                    self.assertEqual(response.status, 200)
                    self.assertIn(expected_type, response.headers.get("Content-Type", ""))

    def test_rejects_unlisted_static_files(self):
        with self.assertRaises(urllib.error.HTTPError) as error:
            urllib.request.urlopen(self.base_url + "/runner.py")
        self.assertEqual(error.exception.code, 404)

    def test_non_object_json_body_returns_400(self):
        request = urllib.request.Request(
            self.base_url + "/api/run",
            data=b"[]",
            headers={"Content-Type": "application/json", "Origin": "null"},
            method="POST",
        )
        with self.assertRaises(urllib.error.HTTPError) as error:
            urllib.request.urlopen(request)
        self.assertEqual(error.exception.code, 400)
        self.assertIn(b"JSON object", error.exception.read())

    def test_loads_four_private_hidden_test_sets(self):
        payload = [
            [{"input": "1\\n", "output": "one"}],
            [],
            [{"input": "2\\n", "output": "two"}],
            [],
        ]
        with patch.dict(runner.os.environ, {"NQT_HIDDEN_CASES_JSON": json.dumps(payload)}):
            loaded = runner.load_hidden_cases()
        self.assertEqual(loaded, [[("1\\n", "one")], [], [("2\\n", "two")], []])

    def test_rejects_invalid_hidden_test_configuration(self):
        with patch.dict(runner.os.environ, {"NQT_HIDDEN_CASES_JSON": json.dumps([[]])}):
            with self.assertRaisesRegex(ValueError, "exactly four"):
                runner.load_hidden_cases()

    def test_refuses_public_local_execution_mode(self):
        with patch.object(runner, "HOST", "0.0.0.0"), patch.object(runner, "JUDGE0_URL", ""):
            with self.assertRaisesRegex(SystemExit, "Refusing to expose"):
                runner.validate_runner_host()

    def test_allows_public_bind_when_remote_runner_is_configured(self):
        with patch.object(runner, "HOST", "0.0.0.0"), patch.object(runner, "JUDGE0_URL", "https://judge0.example"):
            runner.validate_runner_host()


if __name__ == "__main__":
    unittest.main()
