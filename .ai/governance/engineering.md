# Engineering Governance

- Keep the tool simple: CLI and Streamlit UI should remain thin around the sprint capacity/story-point calculations.
- Do not introduce a service backend, database, auth, or deployment surface unless explicitly requested.
- Changes to calculation formulas, default assumptions, validation ranges, or user-facing labels should be deliberate and documented in the completion report.
- Do not change dependencies or CI workflows without explicit scope.
