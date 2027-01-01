# Offline gates hook
Run: `python3 check_offline_gates.py a2_lessons.json src`
Install pre-commit in a git clone (version-controlled, one command):
```sh
git config core.hooksPath hooks
# or copy it: cp hooks/pre-commit .git/hooks/pre-commit && chmod +x .git/hooks/pre-commit
```
The hook `cd`s to `git rev-parse --show-toplevel` first, so relative
paths resolve from the repo root wherever it is invoked from.

## Bypass check
`git commit --no-verify` skips this hook. That is for emergencies only:
- Any commit made with `--no-verify` must be called out in the PR
  description ("hook bypassed: <reason>").
- Reviewers: before approving, run
  `python3 check_offline_gates.py a2_lessons.json src` on the PR head
  and confirm exit 0 — a bypassed commit with a red gate does not merge.
- Repeated bypasses mean the gate is wrong; fix the gate in its own
  change (separate from feature work), don't normalise `--no-verify`.
