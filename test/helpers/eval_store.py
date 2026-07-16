"""
Eval result persistence for Pinpoint tests.

Accumulates results, writes a JSON artifact to ~/.pinpoint-evals/, and prints a
summary table on finalize().
"""

import json
import os
from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

EVAL_DIR = Path.home() / ".pinpoint-evals"


@dataclass
class EvalTestEntry:
    name: str
    suite: str
    tier: str
    passed: bool
    duration_ms: int
    cost_usd: float = 0.0
    judge_scores: Optional[dict] = None
    judge_reasoning: str = ""


@dataclass
class EvalCollector:
    tier: str
    entries: list = field(default_factory=list)

    def add_test(self, entry: EvalTestEntry) -> None:
        self.entries.append(entry)

    def finalize(self) -> None:
        if not self.entries:
            return
        passed = sum(1 for e in self.entries if e.passed)
        total = len(self.entries)
        cost = sum(e.cost_usd for e in self.entries)

        print(f"\n{'='*64}\nPinpoint evals — {self.tier}: {passed}/{total} passed  (~${cost:.2f})\n{'-'*64}")
        for e in self.entries:
            mark = "PASS" if e.passed else "FAIL"
            scores = ""
            if e.judge_scores:
                scores = "  " + " ".join(f"{k[:4]}={v}" for k, v in e.judge_scores.items())
            print(f"  [{mark}] {e.name:<24}{scores}")
        print("=" * 64)

        try:
            EVAL_DIR.mkdir(parents=True, exist_ok=True)
            stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H-%M-%SZ")
            out = EVAL_DIR / f"{self.tier}-{stamp}.json"
            json.dump(
                {"tier": self.tier, "generated_at": stamp,
                 "passed": passed, "total": total, "cost_usd": round(cost, 4),
                 "entries": [asdict(e) for e in self.entries]},
                open(out, "w"), indent=2,
            )
            print(f"Wrote {out}")
        except OSError as e:
            print(f"(could not write eval artifact: {e})")
