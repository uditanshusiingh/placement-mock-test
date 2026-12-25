import unittest
from unittest.mock import patch

import judge0_service


class Judge0ServiceTests(unittest.TestCase):
    def test_advanced_practice_uses_problem_specific_driver_and_hidden_cases(self):
        problem_index = 49
        public_cases = [("visible input\\n", "visible output")]
        hidden_cases = [("hidden input\\n", "hidden output")]
        practice_tests = [[] for _ in range(problem_index + 1)]
        advanced_hidden = [[] for _ in range(problem_index + 1)]
        practice_tests[problem_index] = public_cases
        advanced_hidden[problem_index] = hidden_cases

        with patch.object(judge0_service.runner, "PRACTICE_TESTS", practice_tests), \
             patch.object(judge0_service.runner, "ADVANCED_HIDDEN_TESTS", advanced_hidden), \
             patch("advanced_function_runner.wrap_source", return_value="wrapped source") as wrap:
            result = judge0_service.prepare_cases({
                "language": "python",
                "source": "class Solution: pass",
                "practiceProblem": problem_index,
                "advancedPractice": True,
                "submit": True,
            })

        language, source, cases, visible_count, custom_mode, submit_mode = result
        self.assertEqual(language, "python")
        self.assertEqual(source, "wrapped source")
        self.assertEqual(cases, public_cases + hidden_cases)
        self.assertEqual(visible_count, 1)
        self.assertFalse(custom_mode)
        self.assertTrue(submit_mode)
        wrap.assert_called_once_with("python", "class Solution: pass", problem_index)

    def test_regular_practice_keeps_its_full_public_test_set(self):
        public_cases = [("one\\n", "1"), ("two\\n", "2")]
        practice_tests = [public_cases]
        with patch.object(judge0_service.runner, "PRACTICE_TESTS", practice_tests):
            result = judge0_service.prepare_cases({
                "language": "python",
                "source": "print(1)",
                "practiceProblem": 0,
            })
        self.assertEqual(result[2], public_cases)
        self.assertEqual(result[3], len(public_cases))
        self.assertFalse(result[4])
        self.assertFalse(result[5])


if __name__ == "__main__":
    unittest.main()
