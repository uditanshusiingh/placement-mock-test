import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from advanced_function_runner import AdvancedRunnerError, CPP, starter, wrap_source


class AdvancedFunctionRunnerTests(unittest.TestCase):
    def test_all_39_supported_problems_have_typed_cpp_methods_and_drivers(self):
        self.assertEqual(set(CPP), set(range(39)))
        for problem_index, (signature, driver) in CPP.items():
            with self.subTest(problem=problem_index):
                template = starter("cpp", problem_index)
                self.assertIn(signature, template)
                wrapped = wrap_source("cpp", template, problem_index)
                self.assertIn("int main()", wrapped)
                self.assertIn(driver.strip(), wrapped)

    def test_all_generated_drivers_are_valid_cpp(self):
        compiler = shutil.which("g++")
        if not compiler:
            self.skipTest("g++ is not installed")
        for problem_index in CPP:
            with self.subTest(problem=problem_index), tempfile.TemporaryDirectory() as temp:
                source = starter("cpp", problem_index)
                source = source.replace("// TODO: implement this method", "return {};")
                source = wrap_source("cpp", source, problem_index)
                path = Path(temp) / "main.cpp"
                path.write_text(source, encoding="utf-8")
                result = subprocess.run(
                    [compiler, "-std=c++17", "-fsyntax-only", str(path)],
                    capture_output=True, text=True, timeout=30,
                )
                self.assertEqual(result.returncode, 0, result.stderr)

    def test_problem_specific_signatures(self):
        self.assertIn("bool isPalindrome(string s)", starter("cpp", 0))
        self.assertIn("vector<int> twoSum(vector<int> nums, int target)", starter("cpp", 25))
        self.assertIn("double findMedianSortedArrays", starter("cpp", 38))

    def test_rejects_empty_submission(self):
        with self.assertRaises(AdvancedRunnerError):
            wrap_source("cpp", "  ", 0)

    def test_rejects_missing_problem_index(self):
        with self.assertRaises(AdvancedRunnerError):
            wrap_source("cpp", "class Solution {};", None)


    def test_rejects_problem_without_backend_tests(self):
        with self.assertRaises(AdvancedRunnerError):
            starter("cpp", 39)


    def test_all_39_problems_have_typed_starters_in_four_languages(self):
        for language in ("c", "cpp", "java", "python"):
            for problem_index in range(39):
                with self.subTest(language=language, problem=problem_index):
                    template = starter(language, problem_index)
                    self.assertTrue(template.strip())
                    if language == "cpp":
                        self.assertIn("class Solution", template)
                    elif language == "java":
                        self.assertIn("class Solution", template)
                        self.assertIn("public ", template)
                    elif language == "python":
                        self.assertIn("class Solution:", template)
                        self.assertIn("def ", template)
                    else:
                        self.assertIn("#include", template)
                        self.assertNotIn("class Solution", template)

    def test_rejects_unknown_language(self):
        with self.assertRaises(AdvancedRunnerError):
            starter("javascript", 0)

    def test_rejects_oversized_submission(self):
        with self.assertRaises(AdvancedRunnerError):
            wrap_source("cpp", "x" * 64_001, 0)


if __name__ == "__main__":
    unittest.main()
