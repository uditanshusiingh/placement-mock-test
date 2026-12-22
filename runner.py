from __future__ import annotations

import json
import os
import shutil
import subprocess
import tempfile
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import defaultdict, deque
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent
HOST = os.environ.get("RUNNER_HOST", "127.0.0.1")
PORT = int(os.environ.get("PORT", "8765"))
_origins = os.environ.get("ALLOWED_ORIGINS", "")
ORIGINS = {origin.strip() for origin in _origins.split(",") if origin.strip()} if _origins else {"null", f"http://127.0.0.1:{PORT}", f"http://localhost:{PORT}"}
JUDGE0_URL = os.environ.get("JUDGE0_URL", "").rstrip("/")
JUDGE0_AUTH_TOKEN = os.environ.get("JUDGE0_AUTH_TOKEN", "")
RUNS_PER_MINUTE = max(1, int(os.environ.get("RUNS_PER_MINUTE", "10")))
RATE_LOCK = threading.Lock()
REQUEST_TIMES = defaultdict(deque)
LANGUAGES = {"c", "cpp", "java", "python"}
VISIBLE_TESTS = [
    [
        ("4\n1 3\n2 6\n8 10\n15 18\n", "3\n1 6\n8 10\n15 18"),
        ("2\n5 7\n1 5\n", "1\n1 7"),
        ("3\n4 4\n1 2\n6 9\n", "3\n1 2\n4 4\n6 9"),
        ("4\n1 10\n2 3\n4 5\n10 12\n", "1\n1 12"),
        ("5\n8 9\n1 2\n3 4\n2 3\n10 10\n", "3\n1 4\n8 9\n10 10"),
    ],
    [
        ("1 2 3\n", "2"),
        ("4 2 3\n", "6"),
        ("5 2 4\n", "10"),
        ("3 4 6\n", "12"),
        ("7 5 5\n", "35"),
    ],
    [
        ("xyzxyabe\n", "6"),
        ("abba\n", "2"),
        ("aaaa\n", "1"),
        ("abcdefghijklmnopqrstuvwxyz\n", "26"),
        ("dvdf\n", "3"),
    ],
    [
        ("3 11\n1 2 5\n", "3 11"),
        ("3 6\n1 3 4\n", "2 4"),
        ("2 7\n2 4\n", "-1 0"),
        ("1 0\n7\n", "0 1"),
        ("3 10\n2 3 5\n", "2 3"),
    ],
]


def load_hidden_tests():
    raw = os.environ.get("NQT_HIDDEN_CASES_JSON")
    if raw:
        payload = json.loads(raw)
    else:
        path = Path(os.environ.get("NQT_HIDDEN_CASES_FILE", ROOT / "hidden_cases.json"))
        if not path.is_file():
            raise RuntimeError("Hidden test cases are missing. Configure NQT_HIDDEN_CASES_JSON or NQT_HIDDEN_CASES_FILE.")
        payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, list) or len(payload) != len(VISIBLE_TESTS):
        raise RuntimeError("Hidden tests must contain one test-case list for each coding problem.")
    hidden = []
    for problem_cases in payload:
        if not isinstance(problem_cases, list) or len(problem_cases) != 5:
            raise RuntimeError("Each coding problem must have exactly five hidden test cases.")
        cases = []
        for item in problem_cases:
            if not isinstance(item, dict) or not isinstance(item.get("input"), str) or not isinstance(item.get("output"), str):
                raise RuntimeError("Each hidden test case must have string input and output fields.")
            cases.append((item["input"], item["output"]))
        hidden.append(cases)
    return hidden


HIDDEN_TESTS = load_hidden_tests()
TESTS = [visible + hidden for visible, hidden in zip(VISIBLE_TESTS, HIDDEN_TESTS)]


def normalized(text: str) -> str:
    return " ".join(text.split())


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def end_headers(self):
        origin = self.headers.get("Origin")
        if origin in ORIGINS:
            self.send_header("Access-Control-Allow-Origin", origin)
            self.send_header("Vary", "Origin")
        super().end_headers()

    def do_GET(self):
        route = urllib.parse.urlsplit(self.path).path
        if route == "/health":
            self.send_json(200, {"ok": True, "mode": "judge0" if JUDGE0_URL else "local"})
            return
        if route not in ("/", "/nqt-mock.html"):
            self.send_error(404)
            return
        self.path = "/nqt-mock.html"
        super().do_GET()

    def do_OPTIONS(self):
        origin = self.headers.get("Origin")
        if origin not in ORIGINS:
            self.send_error(403, "Origin not allowed")
            return
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", origin)
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        if self.headers.get("Access-Control-Request-Private-Network") == "true":
            self.send_header("Access-Control-Allow-Private-Network", "true")
        self.send_header("Access-Control-Max-Age", "600")
        self.end_headers()

    def send_json(self, status: int, payload: dict):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if self.path != "/api/run":
            self.send_error(404)
            return
        if self.headers.get("Origin") not in ORIGINS:
            self.send_error(403, "Origin not allowed")
            return
        now = time.monotonic()
        client_ip = self.client_address[0]
        with RATE_LOCK:
            recent = REQUEST_TIMES[client_ip]
            while recent and recent[0] < now - 60:
                recent.popleft()
            if len(recent) >= RUNS_PER_MINUTE:
                self.send_json(429, {"error": "Run limit reached. Please wait a minute before trying again."})
                return
            recent.append(now)
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length <= 0 or length > 128_000:
                self.send_json(413, {"error": "Request too large."})
                return
            request = json.loads(self.rfile.read(length))
            language = request.get("language")
            problem = request.get("problem")
            mock = request.get("mock", 0)
            source = request.get("source", "")
            if language not in LANGUAGES or problem not in (0, 1) or not isinstance(mock, int) or isinstance(mock, bool) or not 0 <= mock <= 9 or not isinstance(source, str):
                self.send_json(400, {"error": "Choose a supported language and coding problem."})
                return
            if not source.strip() or len(source) > 64_000:
                self.send_json(400, {"error": "Enter code (maximum 64 KB)."})
                return
            test_problem = problem + 2 if mock == 1 else problem
            if JUDGE0_URL:
                self.run_with_judge0(language, test_problem, source)
            else:
                self.run_solution(language, test_problem, source)
        except (json.JSONDecodeError, UnicodeDecodeError, ValueError) as exc:
            self.send_json(400, {"error": f"Invalid request: {exc}"})

    def run_solution(self, language: str, problem: int, source: str):
        with tempfile.TemporaryDirectory(prefix="nqt-run-") as temp:
            work = Path(temp)
            if language == "python":
                source_path = work / "main.py"
                source_path.write_text(source, encoding="utf-8")
                run_command = [shutil.which("python") or os.sys.executable, str(source_path)]
                compile_command = None
            elif language == "java":
                source_path = work / "Main.java"
                source_path.write_text(source, encoding="utf-8")
                javac, java = shutil.which("javac"), shutil.which("java")
                if not javac or not java:
                    self.send_json(503, {"error": "Java compiler/runtime was not found."})
                    return
                compile_command = [javac, str(source_path)]
                run_command = [java, "-cp", str(work), "Main"]
            else:
                compiler_name = "gcc" if language == "c" else "g++"
                compiler = shutil.which(compiler_name)
                if not compiler:
                    self.send_json(503, {"error": f"{compiler_name} was not found."})
                    return
                source_path = work / ("main.c" if language == "c" else "main.cpp")
                executable = work / ("main.exe" if os.name == "nt" else "main")
                source_path.write_text(source, encoding="utf-8")
                flags = ["-std=c11"] if language == "c" else ["-std=c++17"]
                compile_command = [compiler, *flags, "-O2", str(source_path), "-o", str(executable)]
                run_command = [str(executable)]

            if compile_command:
                try:
                    compiled = subprocess.run(compile_command, cwd=work, capture_output=True, text=True, timeout=20)
                except subprocess.TimeoutExpired:
                    self.send_json(200, {"compileError": "Compilation timed out."})
                    return
                if compiled.returncode != 0:
                    self.send_json(200, {"compileError": (compiled.stderr or compiled.stdout)[-6000:]})
                    return

            results = []
            for index, (test_input, expected) in enumerate(TESTS[problem]):
                try:
                    completed = subprocess.run(run_command, input=test_input, cwd=work, capture_output=True, text=True, timeout=2)
                    output = completed.stdout[:4000]
                    passed = completed.returncode == 0 and normalized(completed.stdout) == expected
                    hidden = index >= len(VISIBLE_TESTS[problem])
                    row = {"case": index + 1, "hidden": hidden, "passed": passed}
                    if not hidden:
                        row.update({"input": test_input, "expected": expected, "actual": output, "error": completed.stderr[-2000:]})
                    elif completed.returncode != 0:
                        row["error"] = "Program failed on a hidden test case."
                    results.append(row)
                except subprocess.TimeoutExpired:
                    hidden = index >= len(VISIBLE_TESTS[problem])
                    row = {"case": index + 1, "hidden": hidden, "passed": False, "error": "Time limit exceeded (2 seconds)."}
                    if not hidden:
                        row.update({"input": test_input, "expected": expected, "actual": ""})
                    results.append(row)
            self.send_json(200, {"results": results})

    def judge0_request(self, path: str, method: str = "GET", payload=None, timeout: float = 15):
        body = None if payload is None else json.dumps(payload).encode("utf-8")
        headers = {"Content-Type": "application/json", "Accept": "application/json"}
        if JUDGE0_AUTH_TOKEN:
            headers["X-Auth-Token"] = JUDGE0_AUTH_TOKEN
        request = urllib.request.Request(JUDGE0_URL + path, data=body, headers=headers, method=method)
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                return json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="replace")[:2000]
            raise RuntimeError(f"Code service returned HTTP {exc.code}: {detail}") from exc

    def judge0_language_id(self, language: str) -> int:
        languages = self.judge0_request("/languages/")
        candidates = []
        for item in languages:
            name = item.get("name", "").lower()
            if language == "c" and (name.startswith("c (gcc") or name.startswith("c (clang")):
                candidates.append(item)
            elif language == "cpp" and (name.startswith("c++ (gcc") or name.startswith("c++ (clang")):
                candidates.append(item)
            elif language == "java" and name.startswith("java"):
                candidates.append(item)
            elif language == "python" and name.startswith("python") and "pypy" not in name:
                candidates.append(item)
        if not candidates:
            raise RuntimeError(f"Judge0 has no active {language} runtime.")
        return max(candidates, key=lambda item: item.get("id", 0))["id"]

    def run_with_judge0(self, language: str, problem: int, source: str):
        try:
            language_id = self.judge0_language_id(language)
            cases = TESTS[problem]
            submissions = [{"language_id": language_id, "source_code": source, "stdin": test_input, "expected_output": expected, "cpu_time_limit": 2, "wall_time_limit": 5, "memory_limit": 128000} for test_input, expected in cases]
            created = self.judge0_request("/submissions/batch?base64_encoded=false", "POST", {"submissions": submissions}, timeout=25)
            tokens = [item.get("token") for item in created if item.get("token")]
            if len(tokens) != len(cases):
                raise RuntimeError("The code service did not accept all test cases.")
            deadline = time.monotonic() + 45
            results = None
            while time.monotonic() < deadline:
                query = urllib.parse.urlencode({"tokens": ",".join(tokens), "base64_encoded": "false", "fields": "token,stdout,stderr,compile_output,status,time,memory"})
                results = self.judge0_request("/submissions/batch?" + query, timeout=15)
                submissions_by_token = {item.get("token"): item for item in results.get("submissions", [])}
                if len(submissions_by_token) == len(tokens) and all(item.get("status", {}).get("id", 0) not in (1, 2) for item in submissions_by_token.values()):
                    break
                time.sleep(0.5)
            else:
                raise RuntimeError("The code service timed out while running test cases.")

            output_rows = []
            for index, token in enumerate(tokens):
                item = submissions_by_token[token]
                hidden = index >= len(VISIBLE_TESTS[problem])
                status_id = item.get("status", {}).get("id")
                row = {"case": index + 1, "hidden": hidden, "passed": status_id == 3}
                if not hidden:
                    row.update({"input": cases[index][0], "expected": cases[index][1], "actual": item.get("stdout") or "", "error": item.get("compile_output") or item.get("stderr") or item.get("message") or ""})
                elif status_id in (5, 6, 7, 8, 9, 10, 11, 12, 13):
                    row["error"] = item.get("status", {}).get("description", "Execution failed.")
                output_rows.append(row)
            self.send_json(200, {"results": output_rows})
        except (RuntimeError, urllib.error.URLError, TimeoutError, KeyError, TypeError, ValueError) as exc:
            self.send_json(502, {"error": f"Remote code runner error: {exc}"})


if __name__ == "__main__":
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"NQT local coding runner: http://{HOST}:{PORT}", flush=True)
    server.serve_forever()
