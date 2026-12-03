# Website/technology comparison and prototype recommendation (Milestone 0, deliverable H)

**Status: no framework is decided.** MP s8: select one after evidence, via a documented decision (ADR-0002, currently `Proposed`). The comparison below is analysis from general knowledge of these tools; **nothing here was built or measured in Phase 0.** Anything marked "to verify" is exactly what the prototype must prove.

## Environment facts verified in this session
- Python 3.13, Node 22, git 2.43, PyYAML available.
- PyPI reachable (HTTP 200) so a prototype can be installed here; github.com and Colab are **not** testable from this environment (GitHub root returned 400 via the proxy; Colab 000). GitHub Pages deployment and Colab link behaviour therefore cannot be proven here and must be proven in the first approved repo/CI run.

## Candidates
| Criterion | MkDocs Material (+ notebook plugin, e.g. mkdocs-jupyter) | Jupyter Book (MyST / Jupyter Book 2) |
|---|---|---|
| Markdown lessons | Native, simple, good authoring/preview | Native MyST Markdown, richer directives |
| Notebook rendering | Via plugin; rendering quality, execution caching, and search of notebook cells **to verify** | Built for notebooks: execution, caching, cross-references (strong) |
| Navigation and search | Strong built-in client-side search, tabs, nav config | Search available; theme/navigation conventions differ between Jupyter Book 1 and 2 (**ecosystem is mid-transition; to verify current stable guidance**) |
| Accessibility and mobile | Material theme generally good (responsive, keyboard nav); **to audit** | Depends on theme; **to audit** |
| PDF / offline | Plugins exist (e.g. print/PDF plugins); quality **to verify** | PDF via LaTeX/Typst builds; heavier toolchain **to verify** |
| Build time at ~58 notebooks | Static; pre-executed notebooks keep builds fast **to measure** | Can re-execute notebooks (slow) unless cached **to measure** |
| Control of "execute separately in CI" | Natural: execute in a QA job, render stored outputs | Possible via cache; the build tends to couple execution and build |
| Contributor friction | Low (YAML nav + Markdown) | Medium (MyST syntax, config) |
| Maintenance risk | Large community; Recalled from memory and UNVERIFIED: reports that Material for MkDocs entered maintenance mode in late 2025 with a successor planned; check before ADR-0002 | Project is in a major-version transition (to verify) |
| Alignment with MP | MP lists it as "current preferred candidate", explicitly not proven | The source plan's other option |

## Recommendation (to be confirmed by ADR after the spike)
1. Phase 1 keeps **content independent of the site generator**: lessons are plain Markdown with YAML front matter plus standard `.ipynb`; the manifest is YAML; only a thin nav/export script touches the framework. This keeps the framework decision reversible.
2. **Prototype (small, time-boxed, in Milestone 3 -- not Phase 1):** one spike per candidate using the validated pilot lesson (M01-L01) plus the manifest, measuring: notebook render fidelity (code, outputs, images), nav from manifest, search finds notebook text, Lighthouse/axe accessibility scan, mobile layout, build time, page weight, PDF output, and GitHub Pages deploy in CI.
3. **Decision rule:** pick the candidate that passes all mandatory criteria (render, nav, search, accessibility, Pages deploy, no required paid service) with the lowest contributor friction and maintenance risk; record in ADR-0002 with measurements.
4. **Why not earlier:** MP s8 and s12 say the website follows the validated pilot. A spike before the pilot would be evaluated on fake content. Exception: if you want an earlier compatibility signal, a half-day spike on the pilot *brief* output is possible; I do not recommend it.
5. **Hold-back options:** if both candidates prove poor, a minimal custom static renderer is the fallback, but only with an ADR and owner approval (no speculative infrastructure).

## Other decisions noted (no extra infrastructure)
- Discussions: GitHub Discussions + optional Giscus (readers need no account; commenting needs a GitHub account, so it is optional by design).
- Analytics: none in v1 (MP s8).
- Hosting: GitHub Pages, validated in CI during Milestone 3/4.
