"""sitegen: builds the static website (MkDocs Material, decision D-052) from the manifest and content.

Framework-neutral content in `content/` and `curriculum/manifest.yaml` is read; Markdown site sources are written to
`build/site_src/`; `mkdocs build` then produces `build/site/`. Nothing here edits content.
"""
