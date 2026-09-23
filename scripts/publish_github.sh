#!/usr/bin/env bash
# Run on your own computer after reviewing the local package.
# Creates ONE NEW PRIVATE repository. Never overwrites an existing remote.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OWNER="hanmer317"
NAME="llm-steel-structural-design-checks"
TARGET="$OWNER/$NAME"
for tool in gh git python3; do
  if ! command -v "$tool" >/dev/null 2>&1; then
    printf 'Required tool not found: %s\nSee PUBLISH.md.\n' "$tool" >&2
    exit 1
  fi
done
cd "$ROOT"
gh auth status >/dev/null
LOGIN="$(gh api user --jq '.login')"
if [ "$LOGIN" != "$OWNER" ]; then
  printf 'Authenticated as %s; expected %s. No files uploaded.\n' "$LOGIN" "$OWNER" >&2
  exit 1
fi
if gh repo view "$TARGET" >/dev/null 2>&1; then
  printf 'Repository %s already exists. Stopped to avoid overwriting it.\n' "$TARGET" >&2
  exit 1
fi
python3 scripts/validate.py
if [ -d .git ]; then
  TOP="$(git rev-parse --show-toplevel)"
  if [ "$TOP" != "$ROOT" ]; then echo 'Unexpected Git root; stopped.' >&2; exit 1; fi
  if git remote get-url origin >/dev/null 2>&1; then
    echo 'An origin remote already exists. Stopped; inspect it before publishing.' >&2
    exit 1
  fi
else
  git init -b main
fi
# Use local-only privacy-preserving identity if no identity has been configured.
if ! git config user.name >/dev/null 2>&1; then git config --local user.name "$OWNER"; fi
if ! git config user.email >/dev/null 2>&1; then
  USER_ID="$(gh api user --jq '.id')"
  git config --local user.email "${USER_ID}+${OWNER}@users.noreply.github.com"
fi
git add -- .
if ! git diff --cached --quiet; then
  git commit -m 'Add C001 steel design case, tasks, responses, criteria and comparison records'
fi
# Installs the authenticated CLI credential helper; no token is put in this repo.
gh auth setup-git
gh repo create "$TARGET" --private \
  --description 'LLM Performance on Steel Structural Design Checks — source-traceable cases, prompts, responses and evaluation records.' \
  --source="$ROOT" --remote=origin --push
VISIBILITY="$(gh repo view "$TARGET" --json visibility --jq '.visibility')"
printf '\nRepository created: %s\nVisibility: %s\n' "$TARGET" "$VISIBILITY"
gh repo view "$TARGET" --json url --jq '.url'
