# /ship
Description: Execute a spec using Agent Teams.

Usage:
1. Identify the target spec in `specs/active/`.
2. Initialize an Agent Team: Builder + Validator.
3. Builder implements the tasks in the spec.
4. Validator verifies the work.
5. If successful, move spec to `specs/completed/`.
6. Emit a `SpecShipped` event.
