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

## Coverage limits

The checked-in baseline currently contains three cases per problem. The private-bank loader is infrastructure, not a claim that bespoke hidden fixtures have already been authored for all 145 problems. Populate the private JSON bank with independently verified expected outputs before treating it as a comprehensive hidden judge.
