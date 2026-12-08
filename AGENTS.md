<!-- Format follows the AGENTS.md convention, https://github.com/agentsmd/agents.md (MIT), commit d001185d792eb6402a58e4cbef1c228b309ec25d. Text written fresh from this repo's package.json/README; nothing copied. -->
# AGENTS.md — REFUSE

Guidance for coding agents working in this repo. Humans: see README.md.

## What this is
Python MCP server (`mcp_server.py`) that returns ADMIT/REFUSE verdicts for queries, plus demos, calibration sets and tests. Dependencies: `requirements.txt` (`mcp>=1.30,<2`, `pytest>=8.0`; `boto3` optional for the Bedrock path).

## Setup and commands (from README.md)
```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q tests                 # 16 passed on 2026-12-08
python3 calibration/verify_task05.py       # full battery verification
python3 mcp_server.py                      # stdio
python3 mcp_server.py --http --port 8770   # Streamable HTTP at /mcp
```
CI: `.github/workflows/prize-prep-residual.yml` runs `python prize-prep/residual_status.py` on changes under `prize-prep/`.

## Rules
- Run `python -m pytest -q tests` before every commit; keep it green.
- Status claims in README.md must stay measured: if a change moves a number (battery, calibration, held-out), re-run and update it, or mark it open.
- Don't put battery/attack strings into engine source; `tests/test_query_residual.py` checks this.
- Don't add unpublished patent, codec or other proprietary material to this public repo. Keep changes to the demo code shown here.
- Never commit `.venv/`, secrets, or `.env` files.
- Small, reversible commits. Record outside code in CREDITS.md.
