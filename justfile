# Smoke tests for one area, e.g. just smoke api
smoke area:
    pytest tests/{{area}} -m smoke -q

# Nightly: everything, slow tests included
nightly:
    pytest -q
    behave
    npx playwright test
