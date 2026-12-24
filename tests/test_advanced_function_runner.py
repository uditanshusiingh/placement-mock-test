import unittest

from advanced_function_runner import AdvancedRunnerError, wrap_source


class AdvancedFunctionRunnerTests(unittest.TestCase):
    def test_cpp_driver_calls_solution_method(self):
        wrapped = wrap_source("cpp", "class Solution { public: string solve(const string& input) { return input; } };")
        self.assertIn("solution.solve(input)", wrapped)
        self.assertIn("int main()", wrapped)

    def test_java_driver_calls_solution_method(self):
        wrapped = wrap_source("java", "class Solution { public String solve(String input) { return input; } }")
        self.assertIn("new Solution().solve(input)", wrapped)
        self.assertIn("class Main", wrapped)

    def test_python_driver_calls_solution_method(self):
        wrapped = wrap_source("python", "class Solution:\n    def solve(self, input_text):\n        return input_text")
        self.assertIn("Solution().solve(sys.stdin.read())", wrapped)

    def test_c_driver_uses_input_and_output_buffers(self):
        wrapped = wrap_source("c", "void solve(const char *input, char *output, size_t output_capacity) {}")
        self.assertIn("solve(input, output, sizeof(output))", wrapped)
        self.assertIn("fputs(output, stdout)", wrapped)

    def test_rejects_empty_submission(self):
        with self.assertRaises(AdvancedRunnerError):
            wrap_source("cpp", "  ")

    def test_rejects_unsupported_language(self):
        with self.assertRaises(AdvancedRunnerError):
            wrap_source("javascript", "function solve(input) { return input; }")


if __name__ == "__main__":
    unittest.main()
