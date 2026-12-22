# Online deployment

The page can be hosted as a static site, but code execution needs a separate Python API service. The API can use Judge0 so submitted programs run in its sandbox instead of on the public web server.

## Frontend configuration

Set the runner service's public HTTPS origin in the page metadata before publishing:

```html
<meta name="runner-api" content="https://your-runner.example.com">
```

When the page and API share one origin, leave the value empty and route `/api/run` to the Python service.

## Browser code editor

The coding sections load Monaco Editor 0.52.2 from jsDelivr. The static frontend does not need an npm build step or a React dependency for the editor. Browsers must be able to load `cdn.jsdelivr.net` over HTTPS; if that CDN is blocked or unavailable, the coding editor will show a load error. Drafts for each coding problem and language are saved in the visitor's browser local storage.

## Runner service configuration

Deploy `runner.py` as a Python web service and set these environment variables in the host dashboard:

```text
RUNNER_HOST=0.0.0.0
PORT=<port provided by host>
ALLOWED_ORIGINS=https://your-site.example.com
JUDGE0_URL=https://your-judge0.example.com
JUDGE0_AUTH_TOKEN=<server-side secret, if required by Judge0>
NQT_HIDDEN_CASES_JSON=<private JSON for all four coding problems>
RUNS_PER_MINUTE=10
```

Use the host's start command `python runner.py`. Keep the Judge0 token in the server environment; never put it in the HTML. If `JUDGE0_URL` is empty, the runner uses compilers installed on its own machine. That local mode is for personal use and should not be exposed as a public code execution service.

The runner submits each visible and hidden input to Judge0 with CPU, wall-time and memory limits. It returns visible outputs and only pass/fail for hidden tests. Judge0 documents its submission API, execution limits and batch submission endpoints in its [official API documentation](https://ce.judge0.com/docs). The `ce.judge0.com` public service may have its own availability and usage rules; use a Judge0 instance you control or are authorized to use for a public site.

**Startup safety check:** the runner refuses to bind its local compiler-based execution mode to a non-loopback host. If you set `RUNNER_HOST=0.0.0.0` (as required by many hosting providers), you must also configure `JUDGE0_URL`. This prevents an accidental public deployment from executing visitor-submitted programs directly on the web server.

Hidden test data is deliberately excluded from Git. For local use, `hidden_cases.json` is read from the project folder and ignored by `.gitignore`. For deployment, provide the equivalent four-problem JSON through the private `NQT_HIDDEN_CASES_JSON` environment setting or a secret file configured with `NQT_HIDDEN_CASES_FILE`. The order is Mock Test 1's two coding problems, then Mock Test 2's two coding problems. Each problem needs five objects with string `input` and `output` fields.

## Public service notes

- Use HTTPS for both the public page and runner API.
- `ALLOWED_ORIGINS` controls browser CORS. It does not authenticate callers, so also enable request limits at the hosting platform or reverse proxy.
- `RUNS_PER_MINUTE` is a per-process limit. A multi-instance deployment should apply a shared limit at its proxy or gateway.
- Code is sent from the runner service to the configured Judge0 instance for execution. Self-host Judge0 if submissions must stay under your control.
- Do not expose local mode publicly. In local mode, code runs directly on the machine hosting `runner.py`.
