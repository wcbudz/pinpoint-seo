# Pinpoint tests

Two tiers, both run from the repo root.

```bash
pip install -r requirements-test.txt
```

## 1. Unit tests (deterministic, no key, every commit)

Real tests for the Python scripts — scoring logic, citation parsing, key loading, CLI fallbacks. No network, no API key.

```bash
pytest test/unit -q
```

- `test/unit/test_geo_visibility.py` — mention/citation detection, prominence rank, per-observation and topic scoring, share-of-voice, snapshot diffing (isolated to a tmp dir).
- `test/unit/test_geo_perplexity.py` — Perplexity citation parsing, `PERPLEXITY_API_KEY` loading, and the clean no-key fallback (exit code 2). The live API call is not exercised.

## 2. Tier A — SKILL.md quality (LLM judge, opt-in)

Judges every `skills/*/SKILL.md` for **clarity / completeness / actionability** — could an agent execute the skill from the instructions alone? Uses Gemini Flash. Skipped unless `EVALS=1`.

```bash
EVALS=1 GEMINI_API_KEY=... pytest test/test_skill_quality.py -s
```

- Data-driven: every skill under `skills/*/SKILL.md` is judged automatically — no per-skill wiring.
- Thresholds: clarity/completeness/actionability must each be ≥ 4 (of 5).
- Cost: ~$0.01 per skill (~$0.07 for all seven). Results and a summary write to `~/.pinpoint-evals/`.
- Model override: `GEMINI_JUDGE_MODEL=...`. Key: `GEMINI_API_KEY` or `GOOGLE_GENERATIVE_AI_API_KEY`.

## Not built yet

- **Tier B (E2E):** run `claude -p "<eval.prompt>"` against each `evals/evals.json` case and judge the output vs its `expectations[]`. Needs the `claude` CLI, an `ANTHROPIC_API_KEY`, and a mock layer (GSC/GA4/Ahrefs/Perplexity) so runs stay offline. The `evals.json` fixtures are already in the right shape for this.
- **Tier C (routing):** assert each eval prompt resolves to the intended skill via `AGENTS.md` / descriptions.
