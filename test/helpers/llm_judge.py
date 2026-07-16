"""
LLM-as-judge helper for Pinpoint SKILL.md quality evals (Tier A).

Uses Gemini Flash (cheapest option). Set GEMINI_API_KEY or
GOOGLE_GENERATIVE_AI_API_KEY. Model is configurable via GEMINI_JUDGE_MODEL.

Requires: `google-genai` (pip install -r requirements-test.txt). The import is
lazy so nothing here is needed unless an eval actually runs (EVALS=1).
"""

import json
import os
import time
from dataclasses import dataclass

JUDGE_MODEL = os.environ.get("GEMINI_JUDGE_MODEL", "gemini-2.0-flash")

MIN_CLARITY = 4
MIN_COMPLETENESS = 4
MIN_ACTIONABILITY = 4

_client = None


def _get_client():
    global _client
    if _client is not None:
        return _client
    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_GENERATIVE_AI_API_KEY")
    if not api_key:
        raise EnvironmentError(
            "No Gemini API key found. Set GEMINI_API_KEY or GOOGLE_GENERATIVE_AI_API_KEY."
        )
    try:
        from google import genai
    except ImportError:
        raise ImportError("google-genai required — run: pip install -r requirements-test.txt")
    _client = genai.Client(api_key=api_key)
    return _client


def call_judge(prompt: str) -> dict:
    """Call Gemini, return parsed JSON. Retries up to 3x on rate limit."""
    client = _get_client()

    def make_request():
        resp = client.models.generate_content(
            model=JUDGE_MODEL,
            contents=prompt,
            config={"response_mime_type": "application/json", "temperature": 0.0},
        )
        return resp.text

    last_exc = None
    for attempt in range(3):
        try:
            text = make_request()
            break
        except Exception as e:  # noqa: BLE001
            status = getattr(e, "status_code", None) or getattr(e, "code", None)
            if status == 429 or "rate" in str(e).lower() or "quota" in str(e).lower():
                last_exc = e
                time.sleep(2 ** attempt)
            else:
                raise
    else:
        raise last_exc

    try:
        return json.loads(text, strict=False)
    except json.JSONDecodeError as e:
        raise ValueError(f"Judge returned non-JSON: {text[:200]}") from e


@dataclass
class JudgeScore:
    clarity: int
    completeness: int
    actionability: int
    reasoning: str


def judge(section_label: str, content: str) -> JudgeScore:
    """Score a SKILL.md (or section) for how well an agent could execute it."""
    result = call_judge(f"""You are evaluating instructions for an AI agent that performs pain-point SEO and GEO work (customer-pain research, bottom-of-funnel keyword mapping, conversion-first content, AI-answer-engine visibility, and conversion measurement).

The agent reads these instructions to learn how to do the task. It needs to know:
1. What steps to take and in what order.
2. What tools/scripts/inputs to use and with what arguments.
3. What the output should be and what to include.

Rate {section_label} on three dimensions (1-5):
- clarity: can an agent understand what each step does from the text alone?
- completeness: are steps, inputs, tools, and expected output documented, or would the agent have to guess?
- actionability: can an agent execute this correctly without asking follow-up questions?

Scoring guide: 5 excellent (no ambiguity), 4 good (minor inferable gaps), 3 adequate (some guessing), 2 poor (significant gaps), 1 unusable.

Respond with ONLY valid JSON:
{{"clarity": N, "completeness": N, "actionability": N, "reasoning": "brief explanation"}}

Content to evaluate:

{content}""")
    return JudgeScore(
        clarity=int(result["clarity"]),
        completeness=int(result["completeness"]),
        actionability=int(result["actionability"]),
        reasoning=result.get("reasoning", ""),
    )


def run_judge_test(
    name: str,
    suite: str,
    section_label: str,
    content: str,
    collector=None,
    min_clarity: int = MIN_CLARITY,
    min_completeness: int = MIN_COMPLETENESS,
    min_actionability: int = MIN_ACTIONABILITY,
    cost_usd: float = 0.01,
) -> JudgeScore:
    """Judge `content`, record to collector, assert thresholds. Returns the score."""
    t0 = time.time()
    assert len(content) > 100, f"{name}: content not found or too short"

    scores = judge(section_label, content)
    print(f"{name} scores:", scores)

    passed = (
        scores.clarity >= min_clarity
        and scores.completeness >= min_completeness
        and scores.actionability >= min_actionability
    )
    if collector is not None:
        from helpers.eval_store import EvalTestEntry
        collector.add_test(EvalTestEntry(
            name=name, suite=suite, tier="skill-quality", passed=passed,
            duration_ms=int((time.time() - t0) * 1000), cost_usd=cost_usd,
            judge_scores={"clarity": scores.clarity, "completeness": scores.completeness,
                          "actionability": scores.actionability},
            judge_reasoning=scores.reasoning,
        ))

    assert scores.clarity >= min_clarity, f"{name}: clarity {scores.clarity} < {min_clarity} — {scores.reasoning}"
    assert scores.completeness >= min_completeness, f"{name}: completeness {scores.completeness} < {min_completeness} — {scores.reasoning}"
    assert scores.actionability >= min_actionability, f"{name}: actionability {scores.actionability} < {min_actionability} — {scores.reasoning}"
    return scores
