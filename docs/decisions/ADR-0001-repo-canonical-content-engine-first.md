# ADR-0001: GitHub repository is canonical; content engine before website
Status: Accepted (owner-approved priority, MASTER_PROMPT s6/s12)
Context: The asset is the quality/maintainability of learning materials; sites change, content must not depend on one generator.
Decision: Git is the single source of truth. Build schemas, manifest, templates, validators, review workflow first; validate on pilot M01-L01; then build the site. Content stays framework-neutral (Markdown + YAML front matter + .ipynb).
Consequences: First public pages arrive later; framework choice is reversible; some CI design is unproven until a remote exists.
