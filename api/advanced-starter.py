"""Vercel serverless endpoint for Advanced Coding typed starter templates.

The static frontend calls GET /api/advanced-starter?language=cpp&problem=10.
Keep this endpoint in sync with advanced_function_runner.starter().
"""
import json
from http.server import BaseHTTPRequestHandler
from urllib.parse import parse_qs, urlparse

from advanced_function_runner import AdvancedRunnerError, starter


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        query = parse_qs(urlparse(self.path).query)
        language = query.get("language", [""])[0].strip().lower()
        raw_problem = query.get("problem", [""])[0]

        try:
            if not raw_problem.isdigit():
                raise ValueError("Choose a valid Advanced Coding problem.")
            problem_index = int(raw_problem)
            if problem_index < 0 or problem_index >= 39:
                raise ValueError("Typed starter code is available for problems 1–39.")
            code = starter(language, problem_index)
            self._send_json(200, {"starter": code})
        except (AdvancedRunnerError, ValueError, KeyError) as exc:
            self._send_json(400, {"error": str(exc)})
        except Exception:
            self._send_json(500, {"error": "Could not generate the typed starter code."})

    def _send_json(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "public, max-age=300")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
