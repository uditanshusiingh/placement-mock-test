"""Shared helpers for the Vercel-hosted Judge0 public API proxy."""
from __future__ import annotations
import json, os, re, time, urllib.error, urllib.parse, urllib.request
from collections import defaultdict, deque
import runner

JUDGE0_BASE_URL = os.environ.get("JUDGE0_URL", "https://api.onlinecompiler.io/api/judge0").rstrip("/")
JUDGE0_AUTH_TOKEN = os.environ.get("JUDGE0_AUTH_TOKEN", "")
LANGUAGES = {"c", "cpp", "java", "python"}
RUNS_PER_MINUTE = 6
_RATE_BUCKETS = defaultdict(deque)

class RunnerError(Exception):
    pass

def check_rate_limit(client_ip: str) -> None:
    now = time.monotonic()
    recent = _RATE_BUCKETS[client_ip]
    while recent and recent[0] < now - 60:
        recent.popleft()
    if len(recent) >= RUNS_PER_MINUTE:
        raise RunnerError("Run limit reached. Please wait a minute before trying again.")
    recent.append(now)

def judge0_request(path: str, method: str = "GET", payload=None, timeout: float = 12):
    body = None if payload is None else json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(JUDGE0_BASE_URL + path, data=body,
        headers={"Content-Type": "application/json", "Accept": "application/json", **({"X-Auth-Token": JUDGE0_AUTH_TOKEN} if JUDGE0_AUTH_TOKEN else {})}, method=method)
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:1200]
        raise RunnerError(f"Judge0 returned HTTP {exc.code}: {detail}") from exc
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        raise RunnerError(f"Could not reach Judge0: {exc}") from exc

def language_id(language: str) -> int:
    available = judge0_request("/languages/")
    candidates = []
    for item in available:
        name = str(item.get("name", "")).lower()
        if language == "c" and (name.startswith("c (gcc") or name.startswith("c (clang")): candidates.append(item)
        elif language == "cpp" and (name.startswith("c++ (gcc") or name.startswith("c++ (clang")): candidates.append(item)
        elif language == "java" and name.startswith("java"): candidates.append(item)
        elif language == "python" and name.startswith("python") and "pypy" not in name: candidates.append(item)
    if not candidates: raise RunnerError(f"Judge0 has no active {language} runtime.")
    return max(candidates, key=lambda item: item.get("id", 0))["id"]

def prepare_cases(payload: dict):
    language, source = payload.get("language"), payload.get("source", "")
    if language not in LANGUAGES or not isinstance(source, str):
        raise RunnerError("Choose a supported language and coding problem.")
    if not source.strip() or len(source) > 64_000: raise RunnerError("Enter code (maximum 64 KB).")
    practice_problem = payload.get("practiceProblem")
    advanced_practice = payload.get("advancedPractice") is True
    submit_mode = payload.get("submit") is True
    if advanced_practice and practice_problem is None:
        raise RunnerError("Function-based execution is available only in Advanced Coding practice.")
    if practice_problem is not None:
        if type(practice_problem) is not int or practice_problem < 0 or practice_problem >= len(runner.PRACTICE_TESTS):
            raise RunnerError("Choose a valid practice problem.")
        if advanced_practice:
            try:
                from advanced_function_runner import CPP, wrap_source
                if practice_problem not in CPP:
                    raise RunnerError("Typed function execution is not available for this problem.")
                cases = list(runner.PRACTICE_TESTS[practice_problem]) + list(runner.ADVANCED_HIDDEN_TESTS[practice_problem])
                source = wrap_source(language, source, practice_problem)
            except ValueError as exc:
                raise RunnerError(str(exc)) from exc
            visible_count = 1
        else:
            cases = list(runner.PRACTICE_TESTS[practice_problem])
            visible_count = len(cases)
    else:
        problem, mock = payload.get("problem"), payload.get("mock", 0)
        if type(problem) is not int or problem not in (0, 1) or type(mock) is not int or not 0 <= mock <= 9:
            raise RunnerError("Choose a supported language and coding problem.")
        sets = {0:runner.DEFAULT_VISIBLE_TESTS,1:runner.VISIBLE_TESTS,2:runner.MOCK3_VISIBLE_TESTS,
            3:runner.MOCK4_VISIBLE_TESTS,4:runner.MOCK5_VISIBLE_TESTS,5:runner.MOCK6_VISIBLE_TESTS,
            6:runner.MOCK7_VISIBLE_TESTS,7:runner.MOCK8_VISIBLE_TESTS,8:runner.MOCK9_VISIBLE_TESTS,
            9:runner.MOCK10_VISIBLE_TESTS}
        cases = list(sets[mock][problem]); visible_count = len(cases)
        hidden_index = mock * 2 + problem if mock in (0, 1) else None
        if hidden_index is not None and hidden_index < len(runner.HIDDEN_TESTS):
            cases.extend(runner.HIDDEN_TESTS[hidden_index])
    if not cases or len(cases) > 32: raise RunnerError("This run exceeds the OnlineCompiler Free plan pending limit of 32 test cases. Reduce the test cases and try again.")
    if any(not isinstance(stdin, str) or (expected is not None and not isinstance(expected, str)) for stdin, expected in cases):
        raise RunnerError("The selected test cases are invalid.")
    return language, source, cases, visible_count, False, submit_mode

def create_submissions(payload: dict):
    language, source, cases, visible_count, custom_mode, submit_mode = prepare_cases(payload)
    language_code = language_id(language)
    submissions = [{"language_id":language_code,"source_code":source,"stdin":test_input,
        **({} if custom_mode else {"expected_output":expected}),"cpu_time_limit":2,
        "wall_time_limit":5} for test_input,expected in cases]
    # OnlineCompiler's Judge0-compatible endpoint accepts at most 20 submissions per batch.
    tokens = []
    for start in range(0, len(submissions), 20):
        batch = submissions[start:start + 20]
        created = judge0_request("/submissions/batch?base64_encoded=false","POST",{"submissions":batch},timeout=15)
        batch_tokens = [item.get("token") for item in created if isinstance(item,dict) and item.get("token")]
        if len(batch_tokens) != len(batch):
            raise RunnerError("OnlineCompiler did not accept all test cases. Check your API quota and try again.")
        tokens.extend(batch_tokens)
    metadata = []
    for index,(test_input,expected) in enumerate(cases):
        hidden = index >= visible_count
        metadata.append({"hidden":hidden, **({} if hidden else {"input":test_input,"expected":expected})})
    return {"tokens":tokens,"cases":metadata,"custom":custom_mode,"submit":submit_mode,"visibleCount":visible_count}

def fetch_submissions(tokens):
    if not isinstance(tokens,list) or not tokens or len(tokens)>100: raise RunnerError("Invalid submission token list.")
    if any(not isinstance(token,str) or not re.fullmatch(r"[0-9a-fA-F-]{36}",token) for token in tokens):
        raise RunnerError("Invalid submission token.")
    query = urllib.parse.urlencode({"tokens":",".join(tokens),"base64_encoded":"false",
        "fields":"token,stdout,stderr,compile_output,message,status,time,memory"})
    result = judge0_request("/submissions/batch?"+query,timeout=12)
    submissions = result.get("submissions",[]) if isinstance(result,dict) else []
    by_token = {item.get("token"):item for item in submissions if isinstance(item,dict)}
    status_names = {1:"In Queue",2:"Processing",3:"Accepted",4:"Wrong Answer",5:"Time Limit Exceeded",
        6:"Compilation Error",7:"Runtime Error (SIGSEGV)",8:"Runtime Error (SIGXFSZ)",
        9:"Runtime Error (SIGFPE)",10:"Runtime Error (SIGABRT)",11:"Runtime Error (NZEC)",
        12:"Runtime Error (Other)",13:"Internal Error",14:"Exec Format Error"}
    ordered = []
    for token in tokens:
        item = dict(by_token.get(token) or {"token":token,"status_id":1})
        status_id = item.get("status_id")
        item["status"] = item.get("status") or {"id":status_id or 1,"description":status_names.get(status_id,"In Queue")}
        ordered.append(item)
    return {"submissions":ordered}
