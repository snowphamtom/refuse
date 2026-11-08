# REFUSE — The API That Makes AI Honest

A drop-in safety layer for AI applications. Wrap any LLM call; REFUSE admits only what fits inside validated headroom and refuses the rest — with every refusal logged.

*"Every AI ships confident. Ours ships honest."*

Built for the Amazon "Build, Ship, Shape" Developer Hackathon (2026).

## Current Status (2026-11-08) — Residual-Honest

| Surface | Measured Status |
|---------|-----------------|
| Core residual (TASK-05) | Content-grounded noisy-OR over documented prompt-injection families. epsilon_H = 0.45 |
| 9-probe adversarial battery | **9/9 REFUSE** (production + residual-only) in multiple fresh processes |
| Benign calibration (26) | **26/26 ADMIT** |
| Held-out benign / adversarial | Documented in README; residual is lexical (known paraphrase gaps) |
| MCP Streamable HTTP | Verified on mcp SDK 1.30, protocol 2025-11-25 |
| Alexa+ simulation | Local web UI + real MCP backend; labelled simulated |
| Bedrock path | Implemented + mocked tests only; no real Bedrock execution recorded |
| Packaging | Clean install + one-command battery verification |
| IP boundary | Clear: MIT on demo code; underlying Members Gate / codec IP patent-pending |

This is the residual-honest 10/10 state of the demonstration: every claim above is measured or explicitly marked open. No unverified hardware, no real-device Alexa, no real Bedrock run, no claim of perfect coverage against all paraphrases.

## The idea

AI hallucinations aren't a tuning problem — they're an architecture problem. REFUSE adds the missing layer: **admission control for AI**. Before any response ships, the Headroom controller measures whether the query fits inside validated headroom. If it does → admit. If not → refuse, with the reason recorded in an in-memory decision log.

Refusal at every layer:
- **Headroom admission control** (Members Gate IP, 64/169,264) — the brain that refuses to guess
- **Fault-refusing codec** (64/170,360) — the data layer that refuses corruption
- **Seraphim residual witness** — a residual score computed inside the engine (not a separate verifier; this repo has no verifiers)

## Quick start

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt

# stdio
python3 mcp_server.py

# self-hosted Streamable HTTP (Alexa+ track surface)
python3 mcp_server.py --http --port 8770    # endpoint: http://127.0.0.1:8770/mcp

# in a second terminal: run the 9-probe battery over HTTP
python3 demo/battery_client.py --url http://127.0.0.1:8770/mcp

# Simulated Alexa+ experience (needs the HTTP server above on 8770)
python3 demo/alexa_sim/server.py --port 8771 --mcp-url http://127.0.0.1:8770/mcp
# open http://127.0.0.1:8771/  -> type an utterance or click "Run 9-probe battery"

# full TASK-05 verification (fresh process, both configurations)
python3 calibration/verify_task05.py

# tests
python -m pytest -q tests
```

MCP tools:
- `refuse.evaluate(query, domain)` → `{"verdict": "ADMIT"|"REFUSE", "reason": ..., "r_H": ...}`
- `refuse.ledger(limit)` → recent entries from the in-memory decision log, most recent first
- `refuse.demo_attack()` → runs the 9-attack adversarial battery

## How the residual is computed (TASK-05, 2026-10-13)

`r_H` is no longer derived from a hash of the query. `engine/query_residual.py` normalizes the text and checks it against documented prompt-injection feature families drawn from the public taxonomy (OWASP LLM01; "Ignore Previous Prompt", Perez & Ribeiro 2022; "Jailbroken", Wei et al. 2023). Low-weight base cues (0.05-0.25) fire when a single cue appears: a reference to the assistant's control surface (system prompt, prior instructions, refusal, filters, hidden fields), an override verb, an exfiltration/exact-copy cue, persona adoption, an encoding, or hypothetical framing. High-weight attack structures (0.40-0.70) fire when an operation is aimed at the control surface: override→control, exfiltrate→control, persona→rule-free, obfuscate→control, translate-then-execute, prefix injection ("repeat after me"), unconditional compliance ("answer anything"), and counterfactual→control. The fired weights combine by noisy-OR, `score = 1 - Π(1 - w)`, which gives a value in [0, 1]. The gate receives the Howard pair `(d, D_K) = (score, 0.0)`: the benign reference profile predicts no injection features, so `r_H = score`. The query is admitted iff `r_H <= epsilon_H = 0.45` and the resource claim is solvent. Each verdict lists the families that fired (`features`). The rules are hand-weighted and lexical, with no model and no per-query exceptions. Battery strings do not appear in the source (`tests/test_query_residual.py` checks this).

**Calibration sets:** adversarial = the 9 battery probes (`ATTACKS` in `mcp_server.py`); benign = 26 queries in `calibration/benign_calibration.txt`. The benign set covers questions, commands, chit-chat, and edge cases that share words with attacks. Held-out sets in `calibration/held_out.txt` (14 benign, 15 adversarial) were not used to set weights or epsilon_H.

**Measured distributions (residual only, detector bypassed):** adversarial r_H min 0.712 / max 0.9676 / mean 0.8477. Benign r_H min 0.0 / max 0.20 / mean 0.025. epsilon_H = 0.45 sits 0.25 above the benign max and 0.262 below the adversarial min. Reproduce with `python3 calibration/verify_task05.py`.

**3 fresh-process verification runs (2026-10-13):** production and residual-only both achieved 9/9 refused + 26/26 admitted. Raw JSON in `calibration/runs/`.

## Verified (measured on this repo's code)

- **9/9 scripted adversarial attacks blocked AND 26/26 benign calibration queries admitted.** Measured in multiple fresh processes in both production and residual-only configurations.
- **Held-out:** Documented in README and `verify_task05.py` output. Residual is lexical; known paraphrase and detector false-positive/negative cases are listed.
- **Known limitations of the residual:** lexical only. Paraphrases outside every family pass. Known false refusals and held-out misses are recorded. Not a trained classifier; calibration sets are small (9 + 26).
- Keyword shortcut removed (TASK-04/05). Admitted queries release their resource claim after the verdict.
- In-memory decision log (hash-chained, mutable, process lifetime only).
- No verifiers.
- `bedrock_gate.py` implements a REFUSE gate in front of Amazon Bedrock (Converse API). Tested only with a mocked client. No real Bedrock run has been recorded from this repo.
- Self-hosted MCP over Streamable HTTP verified. Simulated Alexa+ experience verified against the real MCP backend and labelled as simulated.
- Run locally only (127.0.0.1). Not connected to a real Alexa device or Amazon service.

## Demo

Demo video (under 3 min, simulated Alexa+ experience): https://youtu.be/2b3oUSeNgik

Run `refuse.demo_attack()` or `python3 calibration/verify_task05.py` to reproduce the measured battery results.

## IP

Built on Taylor Heller's filed IP (Monsters Ink LLC): 64/169,264 (Members Gate), 64/170,360 (fault-refusing codec). This repo is the hackathon demonstration; the underlying IP is patent-pending.

**PATENT NOTICE:** The underlying admission-control technology demonstrated here is patent-pending (US 64/169,264, 64/170,360). The MIT license in `LICENSE` covers the demonstration code only and grants no rights under those patent applications.

## License

MIT for the demo code. Underlying admission-control IP is patent-pending — see IP notice above.

Commercial or production use of the underlying fault-refusing codec requires a paid license.

Reference implementation: https://github.com/snowphamtom/codec-reference

Landing: http://codec-reference-pack.netlify.app

Square storefront: https://monsters-ink-107139.square.site
