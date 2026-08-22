# Repository Context

## Purpose

`SP-calculator` calculates sprint team capacity and converts recommended capacity into story-point budget guidance.

## Stack

- Python
- Streamlit

## Key files

- `calculator.py` — CLI entry point and core capacity/story-point formulas.
- `app.py` — Streamlit UI for the same planning workflow.
- `requirements.txt` — Streamlit dependency.
- `.github/workflows/` — CI and mirror workflows.

## Architecture

This is a simple local utility. Keep calculation rules easy to inspect and keep CLI/UI behavior aligned with the same capacity assumptions.

## Ownership and non-ownership

Owns sprint capacity/story-point budget calculation only. Does not own team planning policy, external agile tooling data, Dulvarn platform governance, production services, auth, or billing.

## External dependencies

- Python runtime
- Streamlit runtime for the web UI
