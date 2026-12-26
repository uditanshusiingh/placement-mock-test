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
STATIC_ASSETS = {
    "/styles.css",
    "/platform-features.js",
    "/platform-enhancements.js",
    "/gate-mock.js",
    "/gate-mock-2022.js",
    "/gate-mock-2023.js",
    "/gate-mock-2024.js",
    "/numerical-pdf-bank.js",
    "/assets/aptitude/Percentages.png",
    "/assets/aptitude/Profit,%20loss%20and%20discount.png",
    "/assets/aptitude/Interest.png",
    "/assets/aptitude/Ratio,%20proportion%20and%20averages.png",
    "/assets/aptitude/Time,%20speed%20and%20distance.png",
    "/assets/aptitude/Work%20and%20pipes.png",
    "/assets/aptitude/Mixtures.png",
    "/assets/aptitude/Probability%20and%20counting.png",
    "/assets/aptitude/Mensuration.png",
    "/assets/notes/DSA%20With%20CPP.pdf",
    "/assets/company-logos/gate.svg",
    "/assets/company-logos/iit-logo.3r3on6zge1fms.webp",
    "/assets/gate/cs_2021.pdf",
    "/assets/gate/cs_2022.pdf",
    "/assets/gate/cs_2023.pdf",
    "/assets/gate/cs_2024_1.pdf",
    "/gate-mock-2024-cs2.js",
    "/assets/gate/cs_2024_2.pdf",
    "/gate-mock-2025-cs1.js",
    "/assets/gate/cs_2025_1.pdf",
    "/gate-mock-2025-cs2.js",
    "/assets/gate/cs_2025_2.pdf",
    "/gate-mock-2026-cs1.js",
    "/gate-mock-2026-cs2.js",
    "/assets/gate/cs_2026_1.pdf",
    "/assets/gate/cs_2026_2.pdf",
}
JS_ASSETS = {
    f"/js/{Path(asset).name}"
    for asset in STATIC_ASSETS
    if asset.endswith(".js")
}

VISIBLE_TESTS = [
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
MOCK3_VISIBLE_TESTS = [
    [
        ("4\n1 3\n2 6\n8 10\n15 18\n", "3\n1 6\n8 10\n15 18"),
        ("2\n5 7\n1 5\n", "1\n1 7"),
        ("3\n4 4\n1 2\n6 9\n", "3\n1 2\n4 4\n6 9"),
    ],
    [
        ("1 2 3\n", "2"),
        ("4 2 3\n", "6"),
        ("5 2 4\n", "10"),
    ],
]
DEFAULT_VISIBLE_TESTS = [
    [
        ("6 8\n1 7 3 5 4 4\n", "3"),
        ("5 10\n5 5 5 5 5\n", "10"),
        ("4 100\n1 2 3 4\n", "0"),
        ("6 6\n0 6 1 5 2 4\n", "3"),
        ("2 0\n0 0\n", "1"),
    ],
    [
        ("4\n1 2 3 1\n", "4"),
        ("5\n2 7 9 3 1\n", "11"),
        ("1\n8\n", "8"),
        ("2\n5 9\n", "9"),
        ("5\n0 0 0 0 0\n", "0"),
    ],
]
MOCK6_VISIBLE_TESTS = [
    [
        ("aaabccdddd\n", "a3bc2d4"),
        ("aabb\n", "aabb"),
        ("zzzzzzzzzzzz\n", "z12"),
        ("abc\n", "abc"),
        ("aaaaaaaaaab\n", "a10b"),
    ],
    [
        ("4 7\n1 1\n3 4\n4 5\n5 7\n", "9"),
        ("3 50\n10 60\n20 100\n30 120\n", "220"),
        ("2 3\n5 10\n6 20\n", "0"),
        ("3 5\n2 10\n3 15\n4 30\n", "30"),
        ("5 10\n2 3\n3 4\n4 5\n5 8\n9 15\n", "15"),
    ],
]

MOCK5_VISIBLE_TESTS = [
    [
        ("3\n", "12321\n 121\n  1\n 121\n12321"),
        ("1\n", "1"),
        ("2\n", "121\n 1\n121"),
        ("4\n", "1234321\n 12321\n  121\n   1\n  121\n 12321\n1234321"),
        ("5\n", "123454321\n 1234321\n  12321\n   121\n    1\n   121\n  12321\n 1234321\n123454321"),
    ],
    [
        ("6\n0 1 1 0 1 1\n", "4"),
        ("3\n1 1 1\n", "0"),
        ("8\n1 1 0 1 0 0 0 1\n", "8"),
        ("2\n0 1\n", "2"),
        ("8\n0 0 1 1 0 1 1 0\n", "8"),
    ],
]

MOCK4_VISIBLE_TESTS = [
    [
        ("3\n", "5\n((()))\n(()())\n(())()\n()(())\n()()()"),
        ("1\n", "1\n()"),
        ("2\n", "2\n(())\n()()"),
        ("4\n", "14\n(((())))\n((()()))\n((())())\n((()))()\n(()(()))\n(()()())\n(()())()\n(())(())\n(())()()\n()((()))\n()(()())\n()(())()\n()()(())\n()()()()"),
        ("3\n", "5\n((()))\n(()())\n(())()\n()(())\n()()()"),
    ],
    [
        ("kitten\nsitting\n", "3"),
        ("sunday\nsaturday\n", "3"),
        ("abc\nabc\n", "0"),
        ("a\nb\n", "1"),
        ("book\nback\n", "2"),
    ],
]


MOCK7_VISIBLE_TESTS = [
    [
        ("3\n1 10\n10 20\n14 16\n", "4\n4\n0"),
        ("1\n1 1000000\n", "78498"),
        ("4\n1 1\n2 2\n2 3\n4 4\n", "0\n1\n2\n0"),
        ("3\n10 10\n10 11\n11 20\n", "0\n1\n4"),
        ("2\n999990 1000000\n999900 999999\n", "0\n8"),
    ],
    [
        ("8\n10 22 9 33 21 50 41 60\n", "5"),
        ("5\n5 5 5 5 5\n", "1"),
        ("6\n3 4 1 5 2 6\n", "4"),
        ("1\n1000000000\n", "1"),
        ("7\n1 2 3 4 5 6 7\n", "7"),
    ],
]

MOCK8_VISIBLE_TESTS = [
    [
        ("3 3\n1 2 3\n4 5 6\n7 8 9\n", "1 2 3 6 9 8 7 4 5"),
        ("3 4\n1 2 3 4\n5 6 7 8\n9 10 11 12\n", "1 2 3 4 8 12 11 10 9 5 6 7"),
        ("1 5\n1 2 3 4 5\n", "1 2 3 4 5"),
        ("4 1\n1\n2\n3\n4\n", "1 2 3 4"),
        ("2 2\n1 2\n3 4\n", "1 2 4 3"),
    ],
    [
        ("3 3\n...\n.#.\n...\n", "2"),
        ("2 2\n.#\n#.\n", "0"),
        ("3 4\n....\n....\n....\n", "10"),
        ("1 1\n.\n", "1"),
        ("2 3\n#..\n...\n", "0"),
    ],
]

MOCK9_VISIBLE_TESTS = [
    [
        ("6\n6 8 0 1 3 9\n", "8 9 1 3 9 -1"),
        ("4\n9 7 5 3\n", "-1 -1 -1 -1"),
        ("5\n3 3 4 3 3\n", "4 4 -1 -1 -1"),
        ("1\n1000000000\n", "-1"),
        ("5\n2 2 2 3 1\n", "3 3 3 -1 -1"),
    ],
    [
        ("3\n10 20\n20 30\n31 40\n", "2"),
        ("4\n1 10\n2 3\n4 5\n6 7\n", "2"),
        ("1\n5 5\n", "1"),
        ("3\n1 2\n3 4\n5 6\n", "1"),
        ("4\n1 5\n2 5\n5 8\n6 7\n", "3"),
    ],
]

MOCK10_VISIBLE_TESTS = [
    [
        ("7\n1 2 2 2 4 4 9\n4\n2\n4\n3\n9\n", "2 4\n5 6\n-1 -1\n7 7"),
        ("1\n5\n2\n5\n6\n", "1 1\n-1 -1"),
        ("5\n1 1 1 1 1\n3\n1\n2\n0\n", "1 5\n-1 -1\n-1 -1"),
        ("6\n1 2 3 4 5 6\n3\n1\n6\n4\n", "1 1\n6 6\n4 4"),
        ("8\n2 2 2 3 3 5 5 5\n4\n2\n3\n5\n4\n", "1 3\n4 5\n6 8\n-1 -1"),
    ],
    [
        ("babad\n", "bab"),
        ("cbbd\n", "bb"),
        ("abc\n", "a"),
        ("aaaa\n", "aaaa"),
        ("forgeeksskeegfor\n", "geeksskeeg"),
    ],
]

PRACTICE_TESTS = [
    [("level\n", "YES"), ("hello\n", "NO"), ("a\n", "YES")],
    [("hello world\n", "3 7"), ("aeiou\n", "5 0"), ("bcdf\n", "0 4")],
    [("5\n", "120"), ("0\n", "1"), ("1\n", "1")],
    [("10\n", "55"), ("1\n", "1"), ("2\n", "1")],
    [("29\n", "YES"), ("1\n", "NO"), ("2\n", "YES")],
    [("12 18\n", "6 36"), ("7 5\n", "1 35"), ("9 9\n", "9 9")],
    [("153\n", "YES"), ("123\n", "NO"), ("0\n", "YES")],
    [("1230\n", "6 321"), ("7\n", "7 7"), ("100\n", "1 1")],
    [("5\n4 9 9 2 7\n", "7"), ("3\n1 2 3\n", "2"), ("4\n5 5 5 5\n", "-1")],
    [("banana\n", "a3 b1 n2"), ("abc\n", "a1 b1 c1"), ("zzza\n", "a1 z3")],
    [("listen\nsilent\n", "YES"), ("hello\nworld\n", "NO"), ("aab\naba\n", "YES")],
    [("5 2\n1 2 3 4 5\n", "3 4 5 1 2"), ("3 0\n7 8 9\n", "7 8 9"), ("4 6\n1 2 3 4\n", "3 4 1 2")],
    [("5\n1 2 4 5\n", "3"), ("2\n1\n", "2"), ("1\n", "1")],
    [("5 9\n2 7 11 15 1\n", "YES"), ("3 10\n1 2 3\n", "NO"), ("4 8\n4 4 1 2\n", "YES")],
    [("9\n-2 1 -3 4 -1 2 1 -5 4\n", "6"), ("5\n-5 -2 -8 -1 -3\n", "-1"), ("3\n1 2 3\n", "6")],
    [("10\n", "1010"), ("0\n", "0"), ("1\n", "1")],
    [("4\n", "1\n1 1\n1 2 1\n1 3 3 1"), ("1\n", "1"), ("2\n", "1\n1 1")],
    [("3\n1 2 3\n4 5 6\n7 8 10\n", "16 15"), ("1\n9\n", "9 9"), ("2\n1 2\n3 4\n", "5 5")],
    [("the quick brown fox jumped\n", "5 jumped"), ("hello world\n", "2 hello"), ("one\n", "1 one")],
    [("7\n4 5 4 6 5 7 6\n", "4 5 6 7"), ("5\n1 1 1 1 1\n", "1"), ("4\n3 2 3 2\n", "3 2")],
    [("{[()]}\n", "YES"), ("([)]\n", "NO"), ("()[]{}\n", "YES")],
    [("MCMXCIV\n", "1994"), ("III\n", "3"), ("IX\n", "9")],
    [("6 23\n2 5 8 12 16 23\n", "6"), ("5 7\n1 3 5 9 11\n", "-1"), ("1 4\n4\n", "1")],
    [("5\n5 1 4 2 8\n", "4"), ("3\n3 2 1\n", "3"), ("4\n1 2 3 4\n", "0")],
    [("3\nflower\nflow\nflight\n", "fl"), ("2\nabc\nab\n", "ab"), ("2\ncat\ndog\n", "-1")],

    [("4 9\n2 7 11 15\n", "0 1"), ("3 6\n3 2 4\n", "1 2"), ("2 6\n3 3\n", "0 1")],
    [("4\n1 2 3 1\n", "true"), ("3\n1 2 3\n", "false"), ("1\n5\n", "false")],
    [("anagram\nnagaram\n", "true"), ("rat\ncar\n", "false"), ("aacc\nccac\n", "false")],
    [("6\neat\ntea\ntan\nate\nnat\nbat\n", "ate eat tea\nbat\nnat tan"), ("3\nabc\nbca\ncab\n", "abc bca cab"), ("2\nhello\nworld\n", "hello\nworld")],
    [("6 2\n1 1 1 2 2 3\n", "1 2"), ("5 1\n4 4 1 2 3\n", "4"), ("6 3\n4 4 1 1 2 2\n", "1 2 4")],
    [("4\n1 2 3 4\n", "24 12 8 6"), ("3\n-1 1 0\n", "0 0 -1"), ("2\n3 4\n", "4 3")],
    [("6\n100 4 200 1 3 2\n", "4"), ("9\n0 3 7 2 5 8 4 6 1\n", "9"), ("5\n1 9 3 10 4\n", "3")],
    [("6 9\n1 3 5 7 9 11\n", "4"), ("5 2\n1 3 5 7 9\n", "-1"), ("1 4\n4\n", "0")],
    [("3 4 3\n1 3 5 7\n10 11 16 20\n23 30 34 60\n", "YES"), ("2 2 13\n1 3\n5 7\n", "NO"), ("1 1 5\n5\n", "YES")],
    [("4 8\n3 6 7 11\n", "4"), ("5 5\n30 11 23 4 20\n", "30"), ("1 1\n10\n", "10")],
    [("5\n3 4 5 1 2\n", "1"), ("7\n4 5 6 7 0 1 2\n", "0"), ("3\n11 13 15\n", "11")],
    [("7 0\n4 5 6 7 0 1 2\n", "4"), ("7 3\n4 5 6 7 0 1 2\n", "-1"), ("1 5\n5\n", "0")],
    [("6\nset foo bar 1\nget foo 1\nget foo 3\nset foo baz 4\nget foo 4\nget foo 0\n", "bar\nbar\nbaz\n-1"), ("4\nset love high 10\nget love 5\nget love 10\nget love 11\n", "-1\nhigh\nhigh"), ("3\nset a x 2\nset a y 5\nget a 4\n", "x")],
    [("2 2\n1 3\n2 4\n", "2.5"), ("2 1\n1 2\n3\n", "2"), ("0 1\n\n5\n", "5")],
    [("A man, a plan, a canal: Panama\n", "true"), ("race a car\n", "false"), ("\n", "true")],
    [("2 9\n2 7\n", "1 2"), ("3 6\n3 2 4\n", "2 3"), ("2 6\n3 3\n", "1 2")],
    [("6\n-1 0 1 2 -1 -4\n", "-1 -1 2\n-1 0 1"), ("3\n0 0 0\n", "0 0 0"), ("3\n1 2 -3\n", "-3 1 2")],
    [("9\n1 8 6 2 5 4 8 3 7\n", "49"), ("2\n1 1\n", "1"), ("3\n1 2 1\n", "2")],
    [("12\n0 1 0 2 1 0 1 3 2 1 2 1\n", "6"), ("3\n2 0 2\n", "0"), ("6\n4 2 0 3 2 5\n", "9")],
    [("([])\n", "true"), ("([)]\n", "false"), ("{}[]()\n", "true")],
    [("7\npush -2\npush 0\npush -3\ngetMin\npop\ntop\ngetMin\n", "-3\n0\n-2"), ("2\npush 5\ngetMin\n", "5"), ("3\npush 4\ntop\npop\n", "4")],
    [("5\n2 1 + 3 *\n", "9"), ("5\n4 13 5 / +\n", "6"), ("3\n10 6 -\n", "4")],
    [("3\n", "((()))\n(()())\n(())()\n()(())\n()()()"), ("1\n", "()"), ("0\n", "")],
    [("8\n73 74 75 71 69 72 76 73\n", "1 1 4 2 1 1 0 0"), ("4\n30 40 50 60\n", "1 1 1 0"), ("3\n30 20 10\n", "0 0 0")],
    [("3 12\n10 8 0\n2 4 1\n", "2"), ("1 10\n3\n2\n", "1"), ("3 100\n0 2 4\n4 4 4\n", "1")],
    [("6\n2 1 5 6 2 3\n", "10"), ("3\n2 4 2\n", "6"), ("1\n5\n", "5")],
    [("6\n7 1 5 3 6 4\n", "5"), ("5\n7 6 4 3 1\n", "0"), ("1\n5\n", "0")],
    [("abcabcbb\n", "3"), ("bbbbb\n", "1"), ("pwwkew\n", "3")],
    [("AABABBA\n1\n", "4"), ("ABAB\n2\n", "4"), ("AAAA\n0\n", "4")],
    [("ab\neidbaooo\n", "true"), ("ab\neidboaoo\n", "false"), ("adc\ndcda\n", "true")],
    [("ADOBECODEBANC\nABC\n", "BANC"), ("a\na\n", "a"), ("a\naa\n", "")],
    [("8 3\n1 3 -1 -3 5 3 6 7\n", "3 3 5 5 6 7"), ("1 1\n5\n", "5"), ("4 2\n1 2 3 4\n", "2 3 4")],
    [("4\n1 3\n6 9\n2 5\n", "1 5\n6 9"), ("0\n5 7\n", "5 7"), ("2\n1 2\n5 7\n2 5\n", "1 7")],
    [("4\n1 3\n2 6\n8 10\n15 18\n", "1 6\n8 10\n15 18"), ("1\n1 5\n", "1 5"), ("3\n1 4\n2 3\n8 10\n", "1 4\n8 10")],
    [("4\n1 2\n2 3\n3 4\n1 3\n", "1"), ("3\n1 2\n1 2\n1 2\n", "2"), ("3\n1 2\n3 4\n5 6\n", "0")],
    [("4\n10 16\n2 8\n1 6\n7 12\n", "2"), ("2\n1 2\n2 3\n", "1"), ("3\n-5 -1\n0 2\n4 8\n", "3")],
    [("3 4\n0 2\n5 10\n13 23\n1 5\n8 12\n15 24\n25 26\n", "1 2\n5 5\n8 10\n15 23\n24 24\n25 26"), ("0 1\n\n1 2\n", ""), ("1 1\n1 5\n2 4\n", "2 4")],
    [("9\n-2 1 -3 4 -1 2 1 -5 4\n", "6"), ("5\n-8 -3 -6 -2 -5\n", "-2"), ("1\n7\n", "7")],
    [("5\n2 3 1 1 4\n", "true"), ("5\n3 2 1 0 4\n", "false"), ("1\n0\n", "true")],
    [("5\n2 3 1 1 4\n", "2"), ("5\n2 3 0 1 4\n", "2"), ("1\n0\n", "0")],
    [("5\n1 2 3 4 5\n3 4 5 1 2\n", "3"), ("3\n2 3 4\n3 4 3\n", "-1"), ("1\n5\n4\n", "0")],
    [("9 3\n1 2 3 6 2 3 4 7 8\n", "true"), ("8 3\n1 2 3 4 5 6 7 8\n", "false"), ("4 1\n1 1 2 2\n", "true")],
    [("ababcbacadefegdehijhklij\n", "9 7 8"), ("eccbbbbdec\n", "10"), ("caedbdedda\n", "1 9")],
    [("5\n1 2 3 4 5\n", "5 4 3 2 1"), ("1\n7\n", "7"), ("0\n", "")],
    [("3 3\n1 2 4\n1 3 4\n", "1 1 2 3 4 4"), ("0 2\n1 3\n", "1 3"), ("2 0\n1 2\n", "1 2")],
    [("4 1\n3 2 0 -4\n", "true"), ("4 -1\n3 2 0 -4\n", "false"), ("1 0\n9\n", "true")],
    [("5\n1 2 3 4 5\n", "1 5 2 4 3"), ("4\n1 2 3 4\n", "1 4 2 3"), ("1\n8\n", "8")],
    [("5 2\n1 2 3 4 5\n", "1 2 3 5"), ("1 1\n9\n", ""), ("2 2\n1 2\n", "2")],    [("3\n7 1\n13 0\n11 2\n", "7:1 13:0 11:2"), ("1\n5 -1\n", "5:-1"), ("2\n1 -1\n2 -1\n", "1:-1 2:-1")],
    [("3 3\n2 4 3\n5 6 4\n", "7 0 8"), ("1 1\n0\n0\n", "0"), ("2 1\n9 9\n1\n", "0 0 1")],
    [("2 5\nput 1 1\nput 2 2\nget 1\nput 3 3\nget 2\n", "1 -1"), ("1 4\nput 2 1\nget 2\nput 2 2\nget 2\n", "1 2"), ("0 2\nput 1 1\nget 1\n", "-1")],
    [("3\n3 1 4 5\n3 1 3 4\n2 2 6\n", "1 1 2 3 4 4 5 6"), ("0\n", ""), ("2\n0\n2 1 2\n", "1 2")],
    [("5 2\n1 2 3 4 5\n", "2 1 4 3 5"), ("6 3\n1 2 3 4 5 6\n", "3 2 1 6 5 4"), ("5 4\n1 2 3 4 5\n", "4 3 2 1 5")],

    [("5\n4 1 2 1 2\n", "4"), ("7\n2 2 3 3 4 4 9\n", "9"), ("1\n-7\n", "-7")],
    [("11\n", "3"), ("0\n", "0"), ("2147483647\n", "31")],
    [("5\n", "0 1 1 2 1 2"), ("0\n", "0"), ("2\n", "0 1 1")],
    [("2 3\n", "5"), ("-2 3\n", "1"), ("-5 -7\n", "-12")],
    [("7\n4 2 7 1 3 6 9\n", "4 7 2 9 6 3 1"), ("3\n1 2 3\n", "1 3 2"), ("1\n8\n", "8")],
    [("3 9 20 null null 15 7\n","3"),("1\n","1"),("null\n","0")],
    [("1 2 3\n","2"),("1 2\n","1"),("1\n","0")],
    [("3 9 20 null null 15 7\n","true"),("1 2 2 3 3 null null 4 4\n","true"),("1 2 2 3 null null null 4\n","false")],
    [("1 2 3\n1 2 3\n","true"),("1 2\n1 null 2\n","false"),("1\n1\n","true")],
    [("3 4 5 1 2\n4 1 2\n","true"),("3 4 5 1 2\n4 1 2 0\n","false"),("1\n0\n","false")],

    [("6 2 8 0 4 7 9 null null 3 5\n2 8\n","6"),("6 2 8 0 4 7 9 null null 3 5\n2 4\n","2"),("2 1\n1 2\n","2")],
    [("3 9 20 null null 15 7\n","3 9 20\n15 7"),("1\n","1"),("null\n","")],
    [("1 2 3 null 5 null 4\n","1 3 4"),("1 2 3 4\n","1 3 4"),("null\n","")],
    [("3 1 4 3 null 1 5\n","4"),("3 3 null 4 2\n","3"),("1\n","1")],
    [("2 1 3\n","true"),("5 1 4 null null 3 6\n","false"),("2 2 2\n","false")],


    [("3 1 4 2\n1\n","1"),("5 3 6 2 4 null null\n3\n","4"),("2 1 3\n2\n","2")],
    [("3\n3 9 20\n9 3 20\n","3 9 20"),("1\n1\n1\n","1"),("3\n1 2 3\n2 1 3\n","1 2 3")],
    [("-10 9 20 null null 15 7\n","42"),("1 2 3\n","6"),("-3\n","-3")],
    [("1 2 3 null null 4 5\n","1,2,3,null,null,4,5\n1 2 3 4 5"),("1\n","1\n1"),("null\n","null\n")],
    [("3 4 5 8 2\n3 5 10 9 4\n","4 5 5 8 8"),("1 5\n2 10\n","5 10"),("2 1 2 3\n3 4 5\n","2 3 4")],


    [("6\n2 7 4 1 8 1\n","1"),("1\n1\n","1"),("2\n2 2\n","0")],
    [("4\n1 3\n-2 2\n0 1\n5 8\n1\n","0 1"),("3\n3 3\n5 -1\n-2 4\n1\n","3 3"),("1\n0 0\n1\n","0 0")],
    [("6\n3 2 1 5 6 4\n2\n","5"),("9\n3 2 3 1 2 4 5 5 6\n4\n","4"),("1\n7\n1\n","7")],
    [("A A A B B B\n2\n","8"),("A A A B B B\n0\n","6"),("A\n3\n","1")],
    [("6\n1 1 5\n2 1 0\n1 2 6\n3 1 2\n2 1 0\n4 1 2\n","5 6\n5 6"),("3\n1 1 9\n2 1 0\n2 2 0\n","9\n"),("4\n1 1 4\n1 1 5\n2 1 0\n2 2 0\n","5 4\n")],

    [("5\n1 1\n1 2\n2 0\n1 3\n2 0\n","1\n1.5"),("3\n1 5\n2 0\n2 0\n","5\n5"),("2\n1 -1\n2 0\n","-1")],
    [("3\n1 2 3\n","#\n1\n1 2\n1 2 3\n1 3\n2\n2 3\n3"),("1\n7\n","#\n7"),("0\n","#")],
    [("4\n2 3 6 7\n7\n","2 2 3\n7"),("3\n2 3 5\n8\n","2 2 2 2\n2 3 3\n3 5"),("1\n1\n2\n","1 1")],
    [("3\n1 2 3\n","1 2 3\n1 3 2\n2 1 3\n2 3 1\n3 1 2\n3 2 1"),("1\n8\n","8"),("2\n-1 0\n","-1 0\n0 -1")],
    [("3\n1 2 2\n","#\n1\n1 2\n1 2 2\n2\n2 2"),("4\n1 2 2 3\n","#\n1\n1 2\n1 2 2\n1 2 2 3\n1 2 3\n1 3\n2\n2 2\n2 2 3\n2 3\n3"),("1\n5\n","#\n5")],
    [("10 1 2 7 6 1 5\n8\n","1 1 6\n1 2 5\n1 7\n2 6"),("2 5 2 1 2\n5\n","1 2 2"),("3 3 1 3\n6\n","3 3")],
    [("3 4\nABCE\nSFCS\nADEE\nABCCED\n","true"),("3 4\nABCE\nSFCS\nADEE\nABCB\n","false"),("2 2\nAB\nCD\nABDC\n","true")],
    [("aab\n","a a b\naa b"),("a\n","a"),("aaa\n","a a a\na aa\naa a\naaa")],
    [("23\n","ad\nae\naf\nbd\nbe\nbf\ncd\nce\ncf"),("2\n","a\nb\nc"),("79\n","pw\npx\npy\npz\nqw\nqx\nqy\nqz\nrw\nrx\nry\nrz\nsw\nsx\nsy\nsz")],
    [("4\n",".Q.. ...Q Q... ..Q.\n..Q. Q... ...Q .Q.."),("1\n","Q"),("2\n","")],

    [("6\ninsert apple\nsearch apple\nsearch app\nstartsWith app\ninsert app\nsearch app\n","true\nfalse\ntrue\ntrue"),("3\ninsert a\nsearch a\nstartsWith b\n","true\nfalse"),("2\ninsert hello\nstartsWith hell\n","true")],
    [("5\naddWord bad\naddWord dad\nsearch pad\nsearch bad\nsearch .ad\n","false\ntrue\ntrue"),("2\naddWord a\nsearch .\n","true"),("3\naddWord at\naddWord bat\nsearch b..\n","true")],
    [("1 1\na\n2\na\nb\n","a"),("2 2\na b\nc d\n1\nab\n","ab"),("1 2\na b\n1\nb\n","b")],
    [("4 5\n11110\n11010\n11000\n00000\n","1"),("3 3\n110\n010\n001\n","2"),("1 1\n0\n","0")],
    [("4\n2 2 4\n2 1 3\n2 2 4\n2 1 3\n","2 4\n1 3\n2 4\n1 3"),("1\n0\n",""),("2\n1 2\n1 1\n","2\n1")],

    [("3 4\n0 0 1 0\n1 1 1 0\n0 1 0 0\n","5"),("2 2\n1 1\n1 0\n","3"),("1 1\n0\n","0")],
    [("3 3\n1 2 2\n3 2 3\n2 4 5\n","0 2\n1 0\n1 2\n2 1\n2 2"),("2 2\n1 1\n1 1\n","0 0\n0 1\n1 0\n1 1"),("1 1\n7\n","0 0")],
    [("4 4\nXXXX\nXOOX\nXXOX\nXOXX\n","X X X X\nX X X X\nX X X X\nX O X X"),("2 2\nOO\nOO\n","O O\nO O"),("1 1\nO\n","O")],
    [("3 3\n2 1 1\n1 1 0\n0 1 1\n","4"),("1 2\n2 1\n","1"),("1 2\n1 0\n","-1")],
    [("2 1\n1 0\n","true"),("2 2\n1 0\n0 1\n","false"),("1 0\n","true")],
    [("2 1\n1 0\n","0 1"),("3 2\n1 0\n2 0\n","0 1 2"),("2 2\n1 0\n0 1\n","")],
    [("hit cog\n6\nhot dot dog lot log cog\n","5"),("hot dog\n5\nhot dot dog lot log\n","3"),("a c\n1\nb\n","0")],
    [("4 3 2\n2 1 1\n2 3 1\n3 4 1\n","2"),("2 1 1\n1 2 5\n","5"),("3 1 1\n1 2 1\n","-1")],
    [("3\n0 0\n2 2\n3 10\n","13"),("1\n1 1\n","0"),("2\n0 0\n2 3\n","5")],
    [("4 4 0 3 1\n0 1 100\n1 2 100\n2 3 100\n0 3 500\n","500"),("3 3 0 2 1\n0 1 100\n1 2 100\n0 2 500\n","200"),("3 1 0 2 0\n0 1 100\n","-1")],
    [("2\n0 2\n1 3\n","3"),("3\n0 1 2\n3 4 5\n6 7 8\n","8"),("1\n7\n","7")],
    [("4\nJFK MUC\nMUC LHR\nLHR SFO\nSFO SJC\n","JFK MUC LHR SFO SJC"),("5\nJFK SFO\nJFK ATL\nSFO ATL\nATL JFK\nATL SFO\n","JFK ATL JFK SFO ATL SFO"),("1\nJFK KUL\n","JFK KUL")],
    [("2\n","2"),("3\n","3"),("5\n","8")],
    [("3\n10 15 20\n","15"),("10\n1 100 1 1 1 100 1 1 100 1\n","6"),("2\n10 15\n","10")],
    [("4\n1 2 3 1\n","4"),("5\n2 7 9 3 1\n","12"),("3\n2 1 1\n","2")],
    [("3\n2 3 2\n","3"),("4\n1 2 3 1\n","4"),("3\n1 2 3\n","3")],
    [("babad\n","bab"),("cbbd\n","bb"),("a\n","a")],
    [("abc\n","3"),("aaa\n","6"),("abba\n","6")],
    [("12\n","2"),("226\n","3"),("06\n","0")],
    [("3\n1 2 5\n11\n","3"),("1\n2\n3\n","-1"),("2\n1 2\n0\n","0")],
    [("4\n2 3 -2 4\n","6"),("3\n-2 0 -1\n","0"),("3\n-2 3 -4\n","24")],
    [("leetcode 2\nleet code\n","true"),("applepenapple 2\napple pen\n","true"),("catsandog 5\ncats dog sand and cat\n","false")],
    [("8\n10 9 2 5 3 7 101 18\n","4"),("6\n0 1 0 3 2 3\n","4"),("5\n7 7 7 7 7\n","1")],
    [("3 7\n","28"),("3 2\n","3"),("1 1\n","1")],
    [("abcde\nace\n","3"),("abc\nabc\n","3"),("abc\ndef\n","0")],
    [("horse\nros\n","3"),("intention\nexecution\n","5"),("abc\nabc\n","0")],
    [("4\n3 1 5 8\n","167"),("2\n1 5\n","10"),("1\n7\n","7")],
]
def normalized(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n").strip("\n")
    return "\n".join(line.rstrip() for line in text.split("\n"))


def outputs_match(actual: str, expected: str) -> bool:
    """Compare output while preserving internal whitespace and blank lines."""
    return normalized(actual) == normalized(expected)


def load_advanced_hidden_cases():
    """Load private hidden tests for all 145 Advanced Coding problems."""
    raw = os.environ.get("NQT_ADVANCED_HIDDEN_CASES_JSON")
    if raw:
        data = json.loads(raw)
    else:
        configured_path = os.environ.get("NQT_ADVANCED_HIDDEN_CASES_FILE")
        path = Path(configured_path) if configured_path else ROOT / "advanced_hidden_cases.json"
        if not path.is_absolute():
            path = ROOT / path
        if not path.is_file():
            return [[] for _ in range(145)]
        data = json.loads(path.read_text(encoding="utf-8"))

    if not isinstance(data, list) or len(data) != 145:
        raise ValueError("Advanced hidden tests must contain exactly 145 problem arrays.")
    validated = []
    for problem_index, problem_cases in enumerate(data):
        if not isinstance(problem_cases, list) or len(problem_cases) > 100:
            raise ValueError(f"Advanced hidden test set {problem_index} must contain at most 100 cases.")
        cases = []
        for case_index, case in enumerate(problem_cases):
            if (not isinstance(case, dict)
                    or not isinstance(case.get("input"), str)
                    or not isinstance(case.get("output"), str)
                    or len(case["input"]) > 16_000
                    or len(case["output"]) > 16_000):
                raise ValueError(
                    f"Advanced hidden case {case_index + 1} for problem {problem_index} "
                    "must contain input/output strings up to 16 KB."
                )
            cases.append((case["input"], case["output"]))
        validated.append(cases)
    return validated


def load_hidden_cases():
    """Load four private problem test sets: two from each of the first two mocks."""
    raw = os.environ.get("NQT_HIDDEN_CASES_JSON")
    if raw:
        data = json.loads(raw)
    else:
        configured_path = os.environ.get("NQT_HIDDEN_CASES_FILE")
        path = Path(configured_path) if configured_path else ROOT / "hidden_cases.json"
        if not path.is_absolute():
            path = ROOT / path
        if not path.is_file():
            return [[], [], [], []]
        data = json.loads(path.read_text(encoding="utf-8"))

    if not isinstance(data, list) or len(data) != 4:
        raise ValueError("Hidden test configuration must be an array containing exactly four problem arrays.")

    validated = []
    for problem_index, problem_cases in enumerate(data):
        if not isinstance(problem_cases, list) or len(problem_cases) > 100:
            raise ValueError(f"Hidden test set {problem_index + 1} must be an array of at most 100 cases.")
        cases = []
        for case_index, case in enumerate(problem_cases):
            if (
                not isinstance(case, dict)
                or not isinstance(case.get("input"), str)
                or not isinstance(case.get("output"), str)
                or len(case["input"]) > 16_000
                or len(case["output"]) > 16_000
            ):
                raise ValueError(
                    f"Hidden test case {case_index + 1} in set {problem_index + 1} "
                    "must contain string input/output values up to 16 KB each."
                )
            cases.append((case["input"], case["output"]))
        validated.append(cases)
    return validated


HIDDEN_TESTS = load_hidden_cases()
ADVANCED_HIDDEN_TESTS = load_advanced_hidden_cases()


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
        parsed = urllib.parse.urlsplit(self.path)
        route = parsed.path
        if route == "/health":
            self.send_json(200, {"ok": True, "mode": "judge0" if JUDGE0_URL else "local"})
            return
        if route == "/api/advanced-starter":
            try:
                query = urllib.parse.parse_qs(parsed.query)
                language = query.get("language", [""])[0]
                raw_problem = query.get("problem", [""])[0]
                if not raw_problem.isdigit():
                    raise ValueError("Choose a valid Advanced Coding problem.")
                from advanced_function_runner import starter
                code = starter(language, int(raw_problem))
                self.send_json(200, {"starter": code})
            except (ValueError, KeyError) as exc:
                self.send_json(400, {"error": str(exc)})
            return
        if route in ("/", "/nqt-mock.html"):
            self.path = "/nqt-mock.html"
            super().do_GET()
            return
        if route in STATIC_ASSETS or route in JS_ASSETS:
            # Serve only the assets required by the single-page app. The
            # base handler still performs its normal path normalization.
            self.path = route + (("?" + parsed.query) if parsed.query else "")
            super().do_GET()
            return
        self.send_error(404)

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
            if not isinstance(request, dict):
                self.send_json(400, {"error": "Request body must be a JSON object."})
                return
            language = request.get("language")
            problem = request.get("problem")
            practice_problem = request.get("practiceProblem")
            mock = request.get("mock", 0)
            source = request.get("source", "")
            is_practice = practice_problem is not None
            advanced_practice = request.get("advancedPractice") is True
            is_custom = request.get("custom") is True
            submit_mode = request.get("submit") is True
            if advanced_practice and not is_practice:
                self.send_json(400, {"error": "Function-based execution is available only in Advanced Coding practice."})
                return
            if not isinstance(language, str) or language not in LANGUAGES or not isinstance(source, str):
                self.send_json(400, {"error": "Choose a supported language and coding problem."})
                return
            if is_practice:
                if not isinstance(practice_problem, int) or isinstance(practice_problem, bool) or practice_problem < 0:
                    self.send_json(400, {"error": "Choose a valid practice problem."})
                    return
                if advanced_practice:
                    if practice_problem >= len(PRACTICE_TESTS):
                        self.send_json(400, {"error": "Typed function tests are not available for this problem."})
                        return
                    cases = list(PRACTICE_TESTS[practice_problem]) + ADVANCED_HIDDEN_TESTS[practice_problem]
                elif practice_problem < len(PRACTICE_TESTS):
                    cases = PRACTICE_TESTS[practice_problem]
                else:
                    raw_cases = request.get("practiceCases")
                    if not isinstance(raw_cases, list) or not 1 <= len(raw_cases) <= 20:
                        self.send_json(400, {"error": "This problem needs at least one valid sample input/output case."})
                        return
                    cases = []
                    for case in raw_cases:
                        if (not isinstance(case, dict) or not isinstance(case.get("input"), str)
                                or not isinstance(case.get("output"), str)
                                or len(case["input"]) > 16_000 or len(case["output"]) > 16_000):
                            self.send_json(400, {"error": "Each sample case must contain input/output strings up to 16 KB."})
                            return
                        cases.append((case["input"], case["output"]))
            else:
                if type(problem) is not int or problem not in (0, 1) or type(mock) is not int or not 0 <= mock <= 9:
                    self.send_json(400, {"error": "Choose a supported language and coding problem."})
                    return
            if not source.strip() or len(source) > 64_000:
                self.send_json(400, {"error": "Enter code (maximum 64 KB)."})
                return
            if advanced_practice:
                from advanced_function_runner import wrap_source
                source = wrap_source(language, source, practice_problem)
            visible_count = (1 if advanced_practice else len(cases)) if is_practice else 0
            if not is_practice:
                test_problem = problem
                selected_tests = {0: DEFAULT_VISIBLE_TESTS, 1: VISIBLE_TESTS, 2: MOCK3_VISIBLE_TESTS, 3: MOCK4_VISIBLE_TESTS, 4: MOCK5_VISIBLE_TESTS, 5: MOCK6_VISIBLE_TESTS, 6: MOCK7_VISIBLE_TESTS, 7: MOCK8_VISIBLE_TESTS, 8: MOCK9_VISIBLE_TESTS, 9: MOCK10_VISIBLE_TESTS}.get(mock, DEFAULT_VISIBLE_TESTS)
                cases = list(selected_tests[test_problem])
                visible_count = len(cases)
                hidden_set_index = mock * 2 + test_problem if mock in (0, 1) else None
                if hidden_set_index is not None:
                    cases.extend(HIDDEN_TESTS[hidden_set_index])
            if JUDGE0_URL:
                self.run_with_judge0(language, problem if not is_practice else 0, source, cases, visible_count=visible_count, submit_mode=submit_mode, custom_mode=is_custom)
            else:
                self.run_solution(language, problem if not is_practice else 0, source, cases, visible_count=visible_count, submit_mode=submit_mode, custom_mode=is_custom)
        except (json.JSONDecodeError, UnicodeDecodeError, ValueError) as exc:
            self.send_json(400, {"error": f"Invalid request: {exc}"})

    def run_solution(self, language: str, problem: int, source: str, cases, visible_count=None, submit_mode=False, custom_mode=False):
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
                    self.send_json(200, {"compileError": "Compilation timed out.", **({"verdict": "Time Limit Exceeded", "passed": 0, "total": len(cases)} if submit_mode else {})})
                    return
                if compiled.returncode != 0:
                    self.send_json(200, {"compileError": (compiled.stderr or compiled.stdout)[-6000:], **({"verdict": "Compilation Error", "passed": 0, "total": len(cases)} if submit_mode else {})})
                    return

            results = []
            for index, (test_input, expected) in enumerate(cases):
                try:
                    completed = subprocess.run(run_command, input=test_input, cwd=work, capture_output=True, text=True, timeout=2)
                    output = completed.stdout[:4000]
                    passed = completed.returncode == 0 and (expected is None or outputs_match(completed.stdout, expected))
                    hidden = index >= (visible_count if visible_count is not None else len(cases))
                    row = {"case": index + 1, "hidden": hidden, "passed": passed, "runtime_error": completed.returncode != 0}
                    if not hidden:
                        row.update({"input": test_input, "expected": expected, "actual": output, "error": completed.stderr[-2000:]})
                    elif completed.returncode != 0:
                        row["error"] = "Program failed on a hidden test case."
                    results.append(row)
                except subprocess.TimeoutExpired:
                    hidden = index >= (visible_count if visible_count is not None else len(cases))
                    row = {"case": index + 1, "hidden": hidden, "passed": False, "error": "Time limit exceeded (2 seconds)." }
                    if not hidden:
                        row.update({"input": test_input, "expected": expected, "actual": ""})
                    results.append(row)
            payload = {"results": results}
            if custom_mode:
                payload["custom"] = True
            if submit_mode:
                payload.update(Handler.submission_summary(results))
            self.send_json(200, payload)

    @staticmethod
    def submission_summary(results):
        passed = sum(1 for row in results if row.get("passed"))
        total = len(results)
        errors = " ".join(str(row.get("error", "")) for row in results).lower()
        if total and passed == total:
            verdict = "Accepted"
        elif "time limit" in errors or "timed out" in errors:
            verdict = "Time Limit Exceeded"
        elif "compilation" in errors or "compiler" in errors:
            verdict = "Compilation Error"
        elif any(row.get("runtime_error") for row in results) or "runtime" in errors or "program failed" in errors or "exception" in errors:
            verdict = "Runtime Error"
        else:
            verdict = "Wrong Answer"
        return {"verdict": verdict, "passed": passed, "total": total}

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

    def run_with_judge0(self, language: str, problem: int, source: str, cases, visible_count=None, submit_mode=False, custom_mode=False):
        try:
            language_id = self.judge0_language_id(language)
            submissions = [{"language_id": language_id, "source_code": source, "stdin": test_input, **({} if custom_mode else {"expected_output": expected}), "cpu_time_limit": 2, "wall_time_limit": 5, "memory_limit": 128000} for test_input, expected in cases]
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
                hidden = index >= (visible_count if visible_count is not None else len(VISIBLE_TESTS[problem]))
                status_id = item.get("status", {}).get("id")
                row = {"case": index + 1, "hidden": hidden, "passed": (status_id in (3, 4) if custom_mode else status_id == 3), "runtime_error": status_id in (7, 8, 9, 10, 11, 12, 13)}
                if not hidden:
                    row.update({"input": cases[index][0], "expected": cases[index][1], "actual": item.get("stdout") or "", "error": item.get("compile_output") or item.get("stderr") or item.get("message") or ""})
                elif status_id in (5, 6, 7, 8, 9, 10, 11, 12, 13):
                    row["error"] = item.get("status", {}).get("description", "Execution failed.")
                output_rows.append(row)
            payload = {"results": output_rows}
            if custom_mode:
                payload["custom"] = True
            if submit_mode:
                payload.update(self.submission_summary(output_rows))
            self.send_json(200, payload)
        except (RuntimeError, urllib.error.URLError, TimeoutError, KeyError, TypeError, ValueError) as exc:
            self.send_json(502, {"error": f"Remote code runner error: {exc}"})


def validate_runner_host():
    if not JUDGE0_URL and HOST not in {"127.0.0.1", "localhost", "::1"}:
        raise SystemExit(
            "Refusing to expose the local code runner on a non-loopback host. "
            "Configure JUDGE0_URL to use an isolated remote execution service."
        )


if __name__ == "__main__":
    validate_runner_host()
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"NQT local coding runner: http://{HOST}:{PORT}", flush=True)
    server.serve_forever()
