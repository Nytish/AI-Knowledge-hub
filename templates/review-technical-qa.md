# Technical QA -- {{LESSON_ID}}

QA reviewer: {{id (not the author)}} · Date: {{YYYY-MM-DD}} · Lesson hash: `{{...}}` · Result: {{pass | changes_requested}}

Record the command and the actual result for each line. Do not mark anything as passed without running it.

| Check | Command | Result |
|---|---|---|
| Static lesson checks | `make validate` | |
| Notebook executes top to bottom in a clean kernel | `PYTHONPATH=tools python -m kb validate-notebooks <path> --execute` | |
| Exercise checks fail on starters and pass on solutions | `PYTHONPATH=tools python -m kb test-exercises <lesson-id>` | |
| Quiz answers (predict-output is executed) | `PYTHONPATH=tools python -m kb validate-lessons <lesson-id>` | |
| No secrets / private data | `kb scan-secrets`, `kb privacy-check` | |
| Opened and run once in fresh Google Colab (manual) | n/a -- note date and Colab Python version | |
| Runtime on CPU (seconds) and peak data size | | |
| Links in "Go deeper" open and match the catalogue | `kb validate-resources --check-urls` (network) | |

## Problems found
1. {{...}}
