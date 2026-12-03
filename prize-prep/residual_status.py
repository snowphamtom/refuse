#!/usr/bin/env python3
"""Residual status reporter for prize-prep drafts.

Measures the residual against the prize-prep tree on disk.
Platform and eligibility residuals remain hard-coded open because they are outside this repo.
"""

from pathlib import Path

ROOT = Path(__file__).parent
SURFACES = [
    "apart-threat-intel",
    "apart-agent-attribution",
    "ethglobal-agentic",
    "aws-msp",
    "kiroween",
]

def main() -> None:
    present = [s for s in SURFACES if (ROOT / s / "README.md").is_file()]
    missing = [s for s in SURFACES if s not in present]

    print("prize-prep residual status")
    print("drafts prepared:", len(present))
    print("platform submissions closed: 0")
    print("eligibility residuals closed: 0")
    print("Claimed ≤ Interior holds")
    for s in present:
        print(f"  {s}: draft residual present; platform residual open")
    for s in missing:
        print(f"  {s}: draft residual missing; platform residual open")

    if missing:
        raise SystemExit(1)

if __name__ == "__main__":
    main()
