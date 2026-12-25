"""End-to-end candidate verdict checks across all supported languages.

These tests execute real candidate submissions through the same local runner path
used by Advanced Coding. A correct implementation must pass; a deliberately wrong
implementation must be rejected by expected-output comparison.
"""
import shutil
import unittest

from advanced_function_runner import starter, wrap_source
from runner import Handler


class _ResponseCapture:
    def __init__(self):
        self.status = None
        self.payload = None

    def send_json(self, status, payload):
        self.status = status
        self.payload = payload


class FourLanguageCandidateExecutionTests(unittest.TestCase):
    CASES = [
        ("racecar\n", "YES"),
        ("abca\n", "NO"),
    ]

    IMPLEMENTATIONS = {
        "c": (
            "int left=0, right=(int)strlen(s)-1; "
            "while(left<right){if(s[left++]!=s[right--])return false;} return true;",
            "return false;",
        ),
        "cpp": (
            "int left=0, right=(int)s.size()-1; "
            "while(left<right){if(s[left++]!=s[right--])return false;} return true;",
            "return false;",
        ),
        "java": (
            "int left=0, right=s.length()-1; "
            "while(left<right){if(s.charAt(left++)!=s.charAt(right--))return false;} return true;",
            "return false;",
        ),
        "python": (
            "        left, right = 0, len(s)-1\n"
            "        while left < right:\n"
            "            if s[left] != s[right]: return False\n"
            "            left += 1; right -= 1\n"
            "        return True",
            "        return False",
        ),
    }

    def _submission(self, language, implementation):
        source = starter(language, 0)
        if language == "python":
            source = source.replace("        return False", implementation, 1)
        elif language == "c":
            source = source.replace("return 0;", implementation, 1)
        elif language == "java":
            source = source.replace("// TODO: implement this method\n        return false;", implementation, 1)
        else:
            source = source.replace("// TODO: implement this method", implementation, 1)
        return wrap_source(language, source, 0)

    def _execute(self, language, source):
        capture = _ResponseCapture()
        Handler.run_solution(
            capture,
            language,
            0,
            source,
            self.CASES,
            visible_count=2,
            submit_mode=True,
        )
        self.assertEqual(capture.status, 200)
        return capture.payload

    def test_correct_candidate_is_accepted_in_all_four_languages(self):
        if not shutil.which("gcc") or not shutil.which("g++"):
            self.skipTest("gcc and g++ are required")
        if not shutil.which("javac") or not shutil.which("java"):
            self.skipTest("javac and java are required")

        for language, (correct, _) in self.IMPLEMENTATIONS.items():
            with self.subTest(language=language):
                result = self._execute(language, self._submission(language, correct))
                self.assertEqual(result["verdict"], "Accepted", result)
                self.assertEqual(result["passed"], 2)
                self.assertEqual(result["total"], 2)

    def test_incorrect_candidate_is_rejected_in_all_four_languages(self):
        if not shutil.which("gcc") or not shutil.which("g++"):
            self.skipTest("gcc and g++ are required")
        if not shutil.which("javac") or not shutil.which("java"):
            self.skipTest("javac and java are required")

        for language, (_, incorrect) in self.IMPLEMENTATIONS.items():
            with self.subTest(language=language):
                result = self._execute(language, self._submission(language, incorrect))
                self.assertEqual(result["verdict"], "Wrong Answer", result)
                self.assertLess(result["passed"], result["total"])


if __name__ == "__main__":
    unittest.main()
