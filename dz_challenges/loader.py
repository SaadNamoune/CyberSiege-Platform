"""Bulk-import DZ challenge pack into a running CyberSiege instance via API."""
from __future__ import annotations
import json
import os
import sys
from .siem_challenges import DZ_SIEM_CHALLENGES
from .osint_challenges import DZ_OSINT_CHALLENGES

try:
    import requests
    _HAS_REQUESTS = True
except ImportError:
    _HAS_REQUESTS = False

ALL_CHALLENGES = DZ_SIEM_CHALLENGES + DZ_OSINT_CHALLENGES


def export_json(path: str = "dz_challenges_export.json") -> None:
    data = []
    for c in ALL_CHALLENGES:
        data.append({
            "name": c.name,
            "category": c.category,
            "description": c.description,
            "value": c.points,
            "type": "standard",
            "state": "hidden",
            "hints": [{"content": h, "cost": 0} for h in c.hints],
        })
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Exported {len(data)} challenges to {path}")


if __name__ == "__main__":
    export_json(sys.argv[1] if len(sys.argv) > 1 else "dz_challenges_export.json")
