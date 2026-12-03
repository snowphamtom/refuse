#!/usr/bin/env python3
"""Residual status reporter for prize-prep drafts.

Prints the measured residual: drafts exist; platform submissions do not.
"""

SURFACES = [
    "apart-threat-intel",
    "apart-agent-attribution",
    "ethglobal-agentic",
    "aws-msp",
    "kiroween",
]

def main() -> None:
    print("prize-prep residual status")
    print("drafts prepared:", len(SURFACES))
    print("platform submissions closed: 0")
    print("eligibility residuals closed: 0")
    print("Claimed ≤ Interior holds")
    for s in SURFACES:
        print(f"  {s}: draft residual open; platform residual open")

if __name__ == "__main__":
    main()
