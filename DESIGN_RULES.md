# Locked mobile design contract (Sachith, 2027-01-01)

Apply to Life Mapping and Romanian course. Invoke new screens with one line:
"Apply the locked mobile design rules + module exceptions and end with the audit table."

- Theme tokens/primitives only; no hardcoded colors/spacing outside tokens (tag exceptions in report).
- Safe areas, keyboard avoidance, 44pt/48dp minimum touch targets, thumb-zone primary actions.
- Loading skeleton, empty, error, long-text truncation handled; no cramped multi-badge cards.
- Romanian exceptions: diacritics ăâîșț + Sinhala/English expansion — wrap/ellipsize rules, crucial words never clipped; audio play/repeat/slow controls 44/48 with clear active state.
- Life Mapping: nodes/milestones primary label + 1 status indicator, details in bottom sheet; pan/zoom viewport insets so thumb actions never overlap.
- Self-audit table: Screen/Component | Flaw | Severity | Fix Applied | Verification. Every "fixed" names file/component + what changed.
- No fake verification: state how layout was actually checked (flexWrap, minHeight, insets, keyboard behavior, viewport size), not just "tested".
