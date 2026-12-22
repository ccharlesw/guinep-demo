# guinep-demo

A small, realistic test suite for trying [guinep](https://github.com/ccharlesw/guinep). It tests a pretend shop, so everything runs offline.

| Kind | Where | Count |
| --- | --- | --- |
| pytest (API) | `tests/api/` | 20 |
| behave (BDD) | `features/` | 6 scenarios |
| Playwright (UI) | `e2e/` | 4, in Chromium and Firefox |
| npm, just, make | `package.json`, `justfile`, `Makefile` | 8 |

## Try it without cloning

Use a virtual environment, so the project's setup installs its tools next to guinep:

```shell
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install guinep guinep-github
guinep --source github:ccharlesw/guinep-demo@main
```

Pick a pull request with **Menu ▸ Switch branch…** to test a change.

## Try it in a clone

```shell
git clone https://github.com/ccharlesw/guinep-demo && cd guinep-demo
python -m pip install -r requirements.txt && npm ci && npx playwright install chromium firefox
guinep
```

## What to try

| Do this | To see |
| --- | --- |
| Type `smoke`, then `source:behave` | One list across every framework |
| Press `v` | The check "Is staging healthy?" with one Run button |
| Press **☁ Run in CI** | The same run in GitHub Actions (needs a token with `actions: write`) |

## Files guinep uses

| File | Why |
| --- | --- |
| `guinep.toml` | Curated entries, environments, checks and `[setup]` |
| `guinep-catalogue.json` | Lists pytest and Playwright tests while browsing |
| `.github/workflows/guinep.yml` | Run in CI. Runs only when started, never on push |

MIT licence.
