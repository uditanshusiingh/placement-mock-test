# Placement Mock Test Platform

A browser-based placement preparation platform with mock tests for aptitude, verbal ability, logical reasoning, advanced aptitude, and coding.

## Features

- **Mock tests:** Practice multiple mock-test sets from one interface.
- **Aptitude sections:** Numerical Ability, Verbal Ability, Logical Reasoning, and Advanced Aptitude.
- **Coding practice:** Two programming problems per applicable mock, with sample/visible test cases.
- **Language support:** C, C++, Java, and Python.
- **Timed practice and results:** Attempt questions, navigate between sections, and review your performance.
- **Local coding runner:** Run submitted code against the configured visible test cases through the Python runner.
- **Optional Judge0 integration:** The runner can use a remote Judge0-compatible service when configured.

## Repository files

| File | Purpose |
| --- | --- |
| `nqt-mock.html` | Main mock-test interface, questions, answer options, answer keys, and coding-problem definitions. |
| `runner.py` | Local HTTP server and coding execution API, including visible test cases for the mock tests. |

## Extended practice features

The browser app includes a local Learning Hub with study targets, flashcards, bookmarks, personal question notes, streak tracking, adaptive section-level recommendations, and JSON backup/restore. These records are stored in the current browser profile. A backup export can be used to move them manually to another browser.

Mock exam enhancements include configurable section durations, section countdown alerts, next-unanswered and next-marked navigation, a pre-submit answer summary, and section/question timing analytics. Coding practice includes difficulty/topic filters, random problem selection, progressive hint reveal, custom input execution, hidden-test submission verdicts, code version history, and run history.

**Deployment boundary:** Google authentication, secure user accounts, cross-device cloud sync, a global leaderboard, and a role-protected question-admin service require a configured backend, database, OAuth credentials, and authorization rules. They are not simulated with client-side localStorage. The current practice runner's test definitions are part of the repository; production-grade hidden tests should be stored server-side outside the public source tree.

## Requirements

- Python 3.9 or newer
- A modern browser
- For local compilation: the required compiler/runtime for the language you select (for example, GCC/G++ for C/C++, and a JDK for Java)

Python's standard library is used by `runner.py`; no third-party Python packages are required.

## Run locally

1. Clone the repository:

   ```bash
   git clone https://github.com/uditanshusiingh/placement-mock-test.git
   cd placement-mock-test
   ```

2. Start the local server and coding runner:

   ```bash
   python runner.py
   ```

3. Open the URL printed in the terminal. By default:

   ```text
   http://127.0.0.1:8765
   ```

The runner serves the mock-test page and exposes:
- `GET /health` — runner health and execution mode.
- `POST /api/run` — submits a coding solution for the selected problem's visible tests.

Stop the server with `Ctrl + C`.

## Optional: remote Judge0 runner

The local runner uses local compiler/runtime commands by default. To route code execution through a Judge0-compatible API, configure these environment variables before starting `runner.py`:

| Variable | Description |
| --- | --- |
| `JUDGE0_URL` | Base URL of the Judge0-compatible API. |
| `JUDGE0_AUTH_TOKEN` | Optional authentication token, if required by the configured service. |

When `JUDGE0_URL` is not set, the runner uses local execution. Keep credentials out of source control; configure them in your local environment or hosting provider's secret settings.

You can also configure:
- `PORT` — server port (default: `8765`).
- `RUNNER_HOST` — bind host (default: `127.0.0.1`).
- `ALLOWED_ORIGINS` — comma-separated list of permitted browser origins.
- `RUNS_PER_MINUTE` — per-client run limit (default: `10`).

## Hosted coding runner (OnlineCompiler.io Judge0-compatible API)

On the Vercel deployment, coding requests are routed through two same-origin Python Functions:

- `POST /api/run` validates the selected language/problem, applies a best-effort per-instance rate limit, and creates Judge0 batch submissions.
- `GET /api/result?tokens=...` retrieves their asynchronous results. The browser polls until all test cases finish.
- OnlineCompiler accepts up to 20 submissions per batch and has a 32-pending-submission limit on its Free plan; this integration batches requests accordingly and caps each run at 32 test cases.
- The hosted endpoint is `https://api.onlinecompiler.io/api/judge0`; the Vercel server sends the secret `JUDGE0_AUTH_TOKEN` as `X-Auth-Token`.
- The browser does not call Judge0 directly. This avoids browser CORS dependencies and keeps the provider endpoint behind the Vercel API routes.
- Local development continues to use `python runner.py` and its local execution path.

**Service limitations:** OnlineCompiler.io Free plan currently advertises 100,000 runs/month, a 32-submission pending limit, and up to 20 submissions per batch. Quotas, concurrency and availability are controlled by the provider and may change. The Vercel rate limiter is in-memory and best-effort; it is not a durable global quota. Do not use this arrangement for high-traffic exams or sensitive submissions.

## Planned Oracle Cloud migration

A private self-hosted Judge0 deployment can be evaluated later if account eligibility, compatible compute and regional capacity allow it. That deployment requires Docker, adequate ARM-compatible images/resources, a secured API endpoint, firewall rules, and persistent PostgreSQL/Redis services. The Vercel proxy will then use a server-side `JUDGE0_URL` setting instead of the public endpoint. No Oracle VM or credentials are created by this repository change.

## Safety

The coding runner executes submitted source code. Use it only with code you trust, and do not expose an unrestricted local execution server to the public internet. For public deployments, use an appropriately isolated remote execution service and configure origin restrictions, rate limits, and secrets securely.

## Contributing

- Keep question text, options, and answer keys consistent.
- Verify calculations and reasoning before changing an answer key.
- Keep each mock's visible coding tests aligned with its coding-problem definitions.
- Avoid unrelated UI or runner changes when correcting question content.

## License

Copyright © 2026 Uditanshu Kumar. All rights reserved.

The project and its contents remain the property of Uditanshu Kumar. No permission is granted to copy, modify, redistribute, publish, or use this project for commercial purposes without prior written permission from the copyright owner.


## Additional dashboard enhancements

- Daily Challenge: one existing mock question is selected per local calendar day; the answer is stored locally after submission.
- Performance Analytics: recent mock score trend is visualized from the browser's saved performance history.
- Topic-wise Practice Arena: topic shortcuts filter the existing coding warm-up library.
- Mock & Paper Archive: quick links to the mock tests already included in the project. These are practice mocks, not verified official previous-year papers.
- Dashboard cards use lightweight entrance motion and respect reduced-motion preferences.

These features use browser localStorage. They do not provide accounts, cloud synchronization, verified official previous-year paper content, or global leaderboards.
