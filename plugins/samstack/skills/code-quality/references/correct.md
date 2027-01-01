# Recurring defects

Issue history, fixes, reversions and regression fixtures can reveal the same bug in several callers.

| Cause | Possible control |
|---|---|
| Duplicate implementations drift apart | One shared implementation |
| An invalid combination of values compiles | A type representing only valid states |
| A forbidden dependency or construct | A static check against a known example |
| A failure only appears with real state | A regression fixture that reproduces it |

A baseline of existing violations lets a lint detect new ones during a migration. A count alone can hide a new violation when an old one disappears.
