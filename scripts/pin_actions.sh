#!/usr/bin/env bash
# Pin every `uses: owner/repo@tag` in .github/workflows/*.yml to a full commit SHA (keeps the tag as a comment).
# Run ONCE, online, by the owner, with an authenticated GitHub CLI (`gh auth login`). Not run in CI. Review the diff.
# Usage: scripts/pin_actions.sh [--dry-run]
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
dry=0; [ "${1:-}" = "--dry-run" ] && dry=1
command -v gh >/dev/null || { echo "gh CLI required" >&2; exit 1; }

grep -rhoE 'uses: *[A-Za-z0-9_.-]+/[A-Za-z0-9_./-]+@v?[0-9][A-Za-z0-9._-]*' .github/workflows/*.yml \
  | sed -E 's/uses: *//' | sort -u | while read -r ref; do
  repo="${ref%@*}"; tag="${ref#*@}"
  owner_repo=$(echo "$repo" | cut -d/ -f1,2)
  sha=$(gh api "repos/${owner_repo}/commits/${tag}" --jq .sha 2>/dev/null || true)
  if ! [[ "$sha" =~ ^[0-9a-f]{40}$ ]]; then echo "could not resolve ${ref}" >&2; continue; fi
  echo "${ref} -> ${sha}"
  if [ "$dry" -eq 0 ]; then
    for f in .github/workflows/*.yml; do
      sed -i -E "s#(uses: *)${repo//\//\\/}@${tag//./\\.}( *\$| +#.*\$)#\1${repo}@${sha} \# ${tag}#" "$f"
    done
  fi
done
echo "Done. Review with: git diff .github/workflows"
