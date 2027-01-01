# DESIGN_RULES.md — Locked mobile design contract (Sachith, 2027-01-01)

Shared global rules + Romanian overrides. Applies to Life Mapping and the Romanian course.

**Trigger:** "Follow DESIGN_RULES.md" — apply these rules, end with the audit table, no fake verification.
Invoke new screens with one line: "Apply the locked mobile design rules + module exceptions and end with the audit table."

**Strict scope:** do not edit unrelated code or refactor unless explicitly requested. Touch only what the task needs.

**Rule changes are separate from feature work** — never mix token/touch-target exceptions into a feature change; propose rule changes on their own.

**Review the Verification column first** — hold any work whose claims lack code-level proof.

## Global rules
- Theme tokens/primitives only; no hardcoded colors/spacing outside tokens (tag exceptions in report).
- Safe areas, keyboard avoidance, 44pt/48dp minimum touch targets, thumb-zone primary actions.
- Loading skeleton, empty, error, long-text truncation handled; no cramped multi-badge cards.
- Self-audit table at the end of every design task (template below). Every "fixed" names file/component + what changed.
- No fake verification: state how layout was actually checked (flexWrap, minHeight, insets, keyboard behavior, viewport size), not just "tested".

## Romanian overrides
- Diacritics ăâîșț + Sinhala/English expansion — wrap/ellipsize rules, crucial words never clipped.
- Audio play/repeat/slow controls 44/48 with clear active state.

## Life Mapping overrides
- Nodes/milestones: primary label + 1 status indicator, details in bottom sheet.
- Pan/zoom viewport insets so thumb actions never overlap.

## Audit table template (exact)
| Screen/Component | Flaw | Severity | Fix Applied | Verification |
|---|---|---|---|---|
|  |  |  |  |  |

## PR checklist
- [ ] Tokens only, no hardcoded colors/spacing (exceptions tagged)
- [ ] Safe areas + keyboard avoidance checked
- [ ] Touch targets ≥44pt/48dp, primary actions in thumb zone
- [ ] Skeleton / empty / error / long-text truncation handled
- [ ] No cramped multi-badge cards
- [ ] Romanian: diacritics ăâîșț not clipped, audio play/repeat/slow 44/48 with active state
- [ ] Scope strict: no unrelated edits/refactors
- [ ] Audit table included, verification method stated honestly (viewport, flexWrap, minHeight, insets, keyboard)
