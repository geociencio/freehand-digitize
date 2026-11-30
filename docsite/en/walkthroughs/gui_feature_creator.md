# `gui/feature_creator.py`

> [!abstract] Geometry → persisted feature
> Simplifies, validates, opens the form and inserts inside one undo command.

## Flow

1. Simplify with the effective tolerance.
2. Validate/replace invalid geometry only with user consent.
3. Create a feature with provider defaults.
4. Open the attribute form when enabled; cancel cleanly.
5. `beginEditCommand` → `addFeature` → `endEditCommand`.
6. Repaint and log errors.

Handles deleted layers and provider rejection without leaking edit commands.
