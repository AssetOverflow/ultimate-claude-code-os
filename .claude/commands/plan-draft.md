# /plan-draft
Description: Create a new implementation spec.

Usage:
1. Ask the user for the feature description.
2. Create a new file in `specs/active/<feature-slug>.md`.
3. Use the canonical template:
   - Title
   - Problem Statement
   - Proposed Solution
   - Acceptance Criteria
   - Task List
4. Emit a `SpecCreated` event via `send_event.py`.
