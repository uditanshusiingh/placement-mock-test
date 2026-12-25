# Phase 3 — Advanced Coding test-case bank

Advanced Coding uses the existing `PRACTICE_TESTS` entries as visible samples plus baseline non-visible checks. The runner now supports an additional private bank for every one of the 145 problems.

## Private hidden bank

Set either `NQT_ADVANCED_HIDDEN_CASES_JSON` or `NQT_ADVANCED_HIDDEN_CASES_FILE`. If neither is set, the runner looks for `advanced_hidden_cases.json` beside `runner.py`. The JSON document must be an array of exactly 145 arrays; array position is the zero-based Advanced Coding problem index.

Each case has this shape:

```json
[
  [
    { "input": "sample stdin", "output": "expected stdout" }
  ],
  [],
  []
]
```

Each problem may have up to 100 private cases. Input and expected output are strings capped at 16 KB each. Empty input and empty expected output are valid. Hidden inputs and expected outputs are never returned to the browser; only case number, pass/fail, and a generic execution failure are returned.

## Evaluation behavior

- CRLF/LF differences and trailing line whitespace are normalized.
- Internal spaces, ordering, and blank lines remain significant.
- Non-zero exit codes fail the case and are classified as runtime errors.
- Compilation failures and timeouts retain their own submission verdicts.
- A wrong answer on any visible or hidden case prevents Accepted.
- The local runner and Judge0 receive the same combined Advanced Coding case list.

## Coverage and independent verification

- `advanced_hidden_cases.json` contains **456 problem-specific fixtures across all 145 indices**; no problem slot is empty.
- Fixtures cover edge/boundary conditions and large inputs, with duplicate/repeated-value cases where the problem semantics permit them.
- `tests/test_advanced_hidden_cases.py` independently recomputes expected output for every fixture using separate Python reference algorithms. CI checks all 145 indices and enforces the 16 KB input/output limit for every case.
- Batch 000–009 was strengthened with strict string, case-sensitive counting, zero/boundary, repeated-value, and 2,500-element cases. The final large-input gaps in indices 2, 13, 15, 21, and 87 were filled. Single-input/one-word/one-element edge fixtures were also added to indices 10, 18, 19, 22, and 24. A bank audit confirms every problem has both an `edge` or `boundary` fixture and a `large` fixture.

## Security limitation

The repository is public. Committing `advanced_hidden_cases.json` makes fixture inputs and expected outputs visible to anyone inspecting GitHub; the runner merely avoids sending them to the browser during normal use. For genuinely secret judge data, deploy the same 145-array JSON through `NQT_ADVANCED_HIDDEN_CASES_JSON` or `NQT_ADVANCED_HIDDEN_CASES_FILE` from a private secret/config store and do not commit the bank to a public repository.

Passing the reference suite establishes that the stored outputs match the independent reference implementations. It does not prove candidate implementations are correct for every possible input; the separate adapter and runtime workflows remain additional checks.
