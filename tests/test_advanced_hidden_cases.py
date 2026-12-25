import json
import math
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BANK = json.loads((ROOT / "advanced_hidden_cases.json").read_text(encoding="utf-8"))


def reference(problem, raw):
    lines = raw.splitlines()
    if problem == 0:
        s = lines[0] if lines else ""
        return "YES" if s == s[::-1] else "NO"
    if problem == 1:
        s = lines[0] if lines else ""
        vowels = sum(ch in "aeiou" for ch in s)
        consonants = sum(ch.isalpha() and ch not in "aeiou" for ch in s)
        return f"{vowels} {consonants}"
    if problem == 2:
        return str(math.factorial(int(raw.strip())))
    if problem == 3:
        n = int(raw.strip())
        a, b = 1, 1
        for _ in range(2, n):
            a, b = b, a + b
        return str(a if n == 1 else b)
    if problem == 4:
        n = int(raw.strip())
        prime = n >= 2 and all(n % d for d in range(2, math.isqrt(n) + 1))
        return "YES" if prime else "NO"
    if problem == 5:
        a, b = map(int, raw.split())
        g = math.gcd(a, b)
        return f"{g} {abs(a // g * b)}"
    if problem == 6:
        n = int(raw.strip())
        digits = str(abs(n))
        return "YES" if sum(int(d) ** len(digits) for d in digits) == n else "NO"
    if problem == 7:
        n = int(raw.strip())
        return f"{sum(map(int, str(n)))} {int(str(n)[::-1])}"
    if problem == 8:
        values = list(map(int, lines[1].split()))
        unique = sorted(set(values), reverse=True)
        return str(unique[1] if len(unique) > 1 else -1)
    if problem == 9:
        from collections import Counter
        counts = Counter(lines[0])
        return " ".join(f"{ch}{counts[ch]}" for ch in sorted(counts))
    if problem == 10:
        return "YES" if sorted(lines[0]) == sorted(lines[1]) else "NO"
    if problem == 11:
        n, k = map(int, lines[0].split())
        values = list(map(int, lines[1].split()))
        k %= n
        return " ".join(map(str, values[k:] + values[:k]))
    if problem == 12:
        n = int(lines[0])
        values = list(map(int, lines[1].split())) if len(lines) > 1 else []
        return str(n * (n + 1) // 2 - sum(values))
    if problem == 13:
        _, target = map(int, lines[0].split())
        values = list(map(int, lines[1].split()))
        seen = set()
        for value in values:
            if target - value in seen:
                return "YES"
            seen.add(value)
        return "NO"
    if problem == 14:
        values = list(map(int, lines[1].split()))
        best = current = values[0]
        for value in values[1:]:
            current = max(value, current + value)
            best = max(best, current)
        return str(best)
    if problem == 15:
        return bin(int(raw.strip()))[2:]
    if problem == 16:
        n = int(raw.strip())
        rows, row = [], [1]
        for _ in range(n):
            rows.append(" ".join(map(str, row)))
            row = [1] + [row[i - 1] + row[i] for i in range(1, len(row))] + [1]
        return "\n".join(rows)
    if problem == 17:
        tokens = list(map(int, raw.split()))
        n = tokens[0]
        matrix = [tokens[1 + i*n:1 + (i+1)*n] for i in range(n)]
        return f"{sum(matrix[i][i] for i in range(n))} {sum(matrix[i][n-1-i] for i in range(n))}"
    if problem == 18:
        words = lines[0].split()
        return f"{len(words)} {max(words, key=len)}"
    if problem == 19:
        values = list(map(int, lines[1].split()))
        seen, result = set(), []
        for value in values:
            if value not in seen:
                seen.add(value)
                result.append(value)
        return " ".join(map(str, result))
    if problem == 20:
        s = lines[0]
        pairs, stack = {")": "(", "]": "[", "}": "{"}, []
        for ch in s:
            if ch in "([{":
                stack.append(ch)
            elif not stack or stack.pop() != pairs.get(ch):
                return "NO"
        return "YES" if not stack else "NO"
    if problem == 21:
        values, s, total = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}, raw.strip(), 0
        for i, ch in enumerate(s):
            total += -values[ch] if i + 1 < len(s) and values[ch] < values[s[i+1]] else values[ch]
        return str(total)
    if problem == 22:
        n, target = map(int, lines[0].split())
        values, lo, hi = list(map(int, lines[1].split())), 0, n
        while lo < hi:
            mid = (lo + hi) // 2
            if values[mid] < target:
                lo = mid + 1
            else:
                hi = mid
        return str(lo + 1 if lo < n and values[lo] == target else -1)
    if problem == 23:
        values, swaps = list(map(int, lines[1].split())), 0
        for end in range(len(values)-1, 0, -1):
            for i in range(end):
                if values[i] > values[i+1]:
                    values[i], values[i+1] = values[i+1], values[i]
                    swaps += 1
        return str(swaps)
    if problem == 24:
        n, words = int(lines[0]), lines[1:]
        prefix = words[0]
        for word in words[1:n]:
            while not word.startswith(prefix):
                prefix = prefix[:-1]
                if not prefix:
                    return "-1"
        return prefix or "-1"
    raise AssertionError(f"No independent oracle for problem {problem}")


class HiddenFixtureReferenceTests(unittest.TestCase):
    def test_every_fixture_for_first_25_problems_matches_reference(self):
        for problem in range(25):
            self.assertTrue(BANK[problem], f"problem {problem} has no hidden fixtures")
            for case_number, case in enumerate(BANK[problem], 1):
                with self.subTest(problem=problem, case=case_number, kind=case.get("kind")):
                    self.assertEqual(reference(problem, case["input"]), case["output"])

    def test_fixture_categories_and_size_limits(self):
        for problem in range(25):
            kinds = {case.get("kind") for case in BANK[problem]}
            self.assertTrue(kinds, f"problem {problem} has no classified fixture")
            for case in BANK[problem]:
                self.assertLessEqual(len(case["input"]), 16_000)
                self.assertLessEqual(len(case["output"]), 16_000)


if __name__ == "__main__":
    unittest.main()
