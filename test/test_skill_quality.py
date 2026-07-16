"""
Tier A — LLM-as-judge evals for Pinpoint SKILL.md quality.

Judges each skill's SKILL.md for clarity / completeness / actionability: could an
agent execute the skill from the instructions alone? Data-driven — every skill
under skills/*/SKILL.md is judged automatically.

Run:  EVALS=1 GEMINI_API_KEY=... pytest test/test_skill_quality.py -s
Cost: ~$0.01 per skill (Gemini Flash). Skipped entirely without EVALS=1.
"""

import glob
import os
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
SKILL_MDS = sorted(glob.glob(str(ROOT / "skills" / "*" / "SKILL.md")))
SKILL_IDS = [Path(p).parent.name for p in SKILL_MDS]

EVALS = bool(os.environ.get("EVALS"))
pytestmark = pytest.mark.skipif(
    not EVALS, reason="Set EVALS=1 (and GEMINI_API_KEY) to run LLM-judge evals"
)


@pytest.fixture(scope="module")
def collector():
    from helpers.eval_store import EvalCollector
    c = EvalCollector("skill-quality")
    yield c
    c.finalize()


@pytest.mark.parametrize("skill_md", SKILL_MDS, ids=SKILL_IDS)
def test_skill_md_quality(skill_md, collector):
    from helpers.llm_judge import run_judge_test
    name = Path(skill_md).parent.name
    content = Path(skill_md).read_text()
    run_judge_test(name, "SKILL.md quality", f"the '{name}' skill instructions", content, collector)
