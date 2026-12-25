"""Independent reference checks for private fixtures, Advanced Coding 0-9.

These oracles intentionally do not call candidate submissions or generated adapters.
They parse the same stdin format and recompute the expected result independently.
"""
from __future__ import annotations

import json
import math
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BANK = json.loads((ROOT / "advanced_hidden_cases.json").read_text(encoding="utf-8"))


def normalized(value: str) -> str:
    value = value.replace("\r\n", "\n").replace("\r", "\n").strip("\n")
    return "\n".join(line.rstrip() for line in value.split("\n"))


def oracle(index: int, raw: str) -> str:
    if index == 0:
        s = raw.rstrip("\n")
        chars = [c.lower() for c in s if c.isascii() and c.isalnum()]
        return "YES" if chars == chars[::-1] else "NO"
    if index == 1:
        s = raw.rstrip("\n")
        vowels = sum(c.lower() in "aeiou" for c in s if c.isascii() and c.isalpha())
        consonants = sum(c.isascii() and c.isalpha() and c.lower() not in "aeiou" for c in s)
        return f"{vowels} {consonants}"
    if index == 2:
        n = int(raw)
        return str(math.factorial(n))
    if index == 3:
        n = int(raw)
        a, b = 0, 1
        for _ in range(n):
            a, b = b, a + b
        return str(a)
    if index == 4:
        n = int(raw)
        if n < 2:
            return "NO"
        d = 2
        while d * d <= n:
            if n % d == 0:
                return "NO"
            d += 1
        return "YES"
    if index == 5:
        a, b = map(int, raw.split())
        g = math.gcd(a, b)
        l = 0 if a == 0 or b == 0 else abs((a // g) * b)
        return f"{g} {l}"
    if index == 6:
        n = int(raw)
        digits = str(abs(n))
        power = len(digits)
        return "YES" if sum(int(c) ** power for c in digits) == n else "NO"
    if index == 7:
        n = int(raw)
        digits = str(abs(n))
        return f"{sum(map(int, digits))} {int(digits[::-1])}"
    if index == 8:
        tokens = list(map(int, raw.split()))
        n, values = tokens[0], tokens[1:]
        if len(values) != n:
            raise AssertionError("Malformed second-largest fixture")
        distinct = sorted(set(values), reverse=True)
        return str(distinct[1] if len(distinct) > 1 else -1)
    if index == 9:
        s = raw.rstrip("\n")
        counts = Counter(s)
        return " ".join(f"{char}{counts[char]}" for char in sorted(counts))
    raise AssertionError(f"No independent oracle for problem index {index}")


class HiddenFixtureBatch000009Tests(unittest.TestCase):
    def test_bank_shape_and_fixture_limits(self):
        self.assertEqual(len(BANK), 145)
        for index in range(10):
            self.assertGreaterEqual(len(BANK[index]), 3)
            for case in BANK[index]:
                self.assertIsInstance(case.get("input"), str)
                self.assertIsInstance(case.get("output"), str)
                self.assertLessEqual(len(case["input"]), 16_000)
                self.assertLessEqual(len(case["output"]), 16_000)
                self.assertIn(case.get("kind"), {"edge", "duplicate", "large", "boundary"})

    def test_every_fixture_in_batch_matches_independent_oracle(self):
        for index in range(10):
            for case in BANK[index]:
                with self.subTest(problem=index, fixture=case.get("id", case.get("kind"))):
                    self.assertEqual(
                        normalized(case["output"]),
                        normalized(oracle(index, case["input"])),
                    )


if __name__ == "__main__":
    unittest.main()
