PY ?= .venv/bin/python
KB = PYTHONPATH=tools $(PY) -m kb

.PHONY: setup test validate validate-safe notebooks exercises ci-local install-hooks

setup:            ## create .venv and install pinned tools
	python3 -m venv .venv && .venv/bin/pip install -q -r requirements-dev.txt

test:             ## unit tests for the content engine
	$(PY) -m pytest

validate:         ## curriculum, resources, templates, lessons, secrets, privacy (no network; runs quiz predict-output snippets)
	$(KB) validate-all

validate-safe:    ## same, without executing any quiz code (use when reviewing an untrusted branch locally)
	KB_NO_EXEC=1 $(KB) validate-all

notebooks:        ## static checks + execute every lesson notebook in a fresh kernel
	$(KB) validate-notebooks --execute

exercises:        ## execute all lesson notebooks and prove every exercise check (starter fails, solution passes)
	$(KB) run-lessons --all

ci-local: test validate exercises   ## local equivalent of the CI checks (transition check needs a git base)

install-hooks:    ## copy scripts/pre-commit to .git/hooks (privacy-check + scan-secrets before each commit)
	cp scripts/pre-commit .git/hooks/pre-commit && chmod +x .git/hooks/pre-commit
