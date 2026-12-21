.PHONY: test bdd ui

test: ## API tests
	pytest -q

bdd: ## BDD scenarios
	behave

ui: ## UI tests in Chromium
	npx playwright test --project=chromium
