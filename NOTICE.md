# Notice: licences, attribution and independence

## Two licences
| What | Licence | File |
|---|---|---|
| Educational content: lesson text, briefs, quizzes, diagrams, the markdown cells of notebooks, documentation | Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0) | `LICENSE-CONTENT` |
| Original code: tools, tests, workflows, and the code cells of notebooks | MIT License | `LICENSE` |

Notebooks mix both: markdown cells are CC BY-SA 4.0 and code cells are MIT. Each lesson's front matter states this
(`license_content: CC-BY-SA-4.0`, `license_code: MIT`).

**Suggested attribution when you reuse lesson content:** "From *Free AI/ML Knowledge Base* by the Free AI/ML
Knowledge Base contributors, licensed CC BY-SA 4.0" plus a link to the source lesson, and a note of any changes you made.

## Third-party material
- External learning resources are **linked**, not copied, unless this file and the lesson say otherwise. Each one is
  recorded in `resources/catalogue.yaml` with its access conditions and licence. Free to access does not mean openly
  licensed.
- Datasets are used only after their licence is verified (decision D-012); attribution required by a dataset's
  licence is given in the lesson that uses it and listed below.
- Adapted or redistributed third-party items: none in the lesson text. The built website and the offline copy
  redistribute the software components below.

### Redistributed third-party components (website and offline copy)
| Component | Version | Licence | Where |
|---|---|---|---|
| Pyodide (Python in the browser, for the exercise runner) | 314.0.7 | MPL-2.0 | `assets/runner/vendor/pyodide/` in the built site; licence text at `assets/licenses/pyodide-MPL-2.0.txt`; fetched and checksum-verified by `prototypes/browser-runner/fetch_vendor.sh` |
| Material for MkDocs (theme: stylesheets, scripts, icons) | 9.8.2 | MIT | `assets/` in the built site (from the `mkdocs-material` package) |
| MkDocs (site generator; not shipped, builds the pages) | 1.6.1 | BSD-2-Clause | build tool only |
| iframe-worker (offline search shim) | 1.0.4 | MIT | `site/assets/vendor/`, offline copy only; licence `iframe-worker-LICENSE.txt` |

### Datasets
| Dataset | Source | Licence | Credit |
|---|---|---|---|
| Iris, Wine, Breast Cancer Wisconsin (Diagnostic), Optical Recognition of Handwritten Digits (bundled with scikit-learn) | UCI Machine Learning Repository, via scikit-learn's toy datasets | CC BY 4.0 | Each lesson and project that uses one names the dataset and credits the UCI Machine Learning Repository under CC BY 4.0, as recorded in `resources/catalogue.yaml` (RES-SKLEARN-TOY-DATASETS) |
| All other data in lessons and projects | generated in the notebooks with a fixed random seed (synthetic) | part of this project (CC BY-SA 4.0 text, MIT code) | none needed |

## Independence
This is an independent, community project. It is not affiliated with, endorsed by, or equivalent to any university,
institute, certificate programme or company. Course and product names mentioned in lessons belong to their owners
and are used only to describe them.
