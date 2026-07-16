"""
Deterministic unit tests for scripts/geo_visibility.py — the AI-visibility
scoring engine. No API key or network required; runs on every commit.
"""

import json
import geo_visibility as gv


# ---- host / term matching ----

def test_norm_host_strips_scheme_and_www():
    assert gv.norm_host("https://www.Deputy.com/path") == "deputy.com"
    assert gv.norm_host("Deputy.com") == "deputy.com"
    assert gv.norm_host("www.acme.com") == "acme.com"
    assert gv.norm_host("") == ""


def test_host_matches_exact_and_subdomain():
    assert gv.host_matches("acme.com", "acme.com")
    assert gv.host_matches("blog.acme.com", "acme.com")       # subdomain
    assert gv.host_matches("https://acme.com/x", "acme.com")  # url form
    assert not gv.host_matches("deputy.com", "acme.com")


def test_first_index_respects_word_boundaries():
    assert gv.first_index("we love acme scheduling", ["Acme"]) == 8
    assert gv.first_index("acmecorp tool", ["Acme"]) == -1     # no boundary → no match
    assert gv.first_index("nothing here", ["Acme"]) == -1


# ---- scoring ----

CFG = {
    "brand_terms": ["Acme", "AcmeSchedule"],
    "brand_domains": ["acme.com"],
    "competitors": ["Deputy", "Homebase"],
    "competitor_domains": {"Deputy": "deputy.com"},
}


def _score(obs):
    return gv.score_observation(obs, CFG)


def test_mentioned_cited_recommended_rank1_caps_at_100():
    s = _score({
        "topic": "t", "engine": "perplexity", "method": "api",
        "answer_text": "AcmeSchedule beats Deputy and Homebase.",
        "cited_domains": ["acme.com", "deputy.com"], "brand_recommended": True,
    })
    assert s["brand_mentioned"] and s["brand_cited"]
    assert s["rank"] == 1
    assert s["score"] == 100   # base 85 + rank 15 + rec 5, capped


def test_mentioned_only_behind_a_competitor_gets_rank2():
    s = _score({
        "topic": "t", "engine": "chatgpt", "method": "paste",
        "answer_text": "Deputy is great. Acme is okay too.",
        "cited_domains": [],
    })
    assert s["brand_mentioned"] and not s["brand_cited"]
    assert s["rank"] == 2               # Deputy appears before Acme
    assert s["score"] == 59             # base 50 + rank2 9


def test_absent_scores_zero():
    s = _score({
        "topic": "t", "engine": "web_proxy", "method": "web_proxy",
        "answer_text": "Deputy and Homebase are the options.",
        "cited_domains": ["deputy.com"],
    })
    assert not s["brand_mentioned"] and not s["brand_cited"]
    assert s["score"] == 0


def test_web_proxy_cited_not_mentioned_uses_cited_position():
    s = _score({
        "topic": "t", "engine": "web_proxy", "method": "web_proxy",
        "answer_text": "",
        "cited_domains": ["acme.com", "deputy.com"],
    })
    assert s["brand_cited"] and not s["brand_mentioned"]
    assert s["cited_position"] == 1
    assert s["score"] == 90             # base 75 + rank1 15


def test_competitor_detection_lists_present_competitors():
    s = _score({
        "topic": "t", "engine": "chatgpt", "method": "paste",
        "answer_text": "Deputy and Acme are both fine.",
        "cited_domains": [],
    })
    assert "Deputy" in s["competitors_present"]
    assert "Homebase" not in s["competitors_present"]


# ---- aggregation ----

def test_aggregate_topic_average_and_program_rollup():
    scored = [
        _score({"topic": "A", "engine": "perplexity", "method": "api",
                "answer_text": "AcmeSchedule beats Deputy.", "cited_domains": ["acme.com"],
                "brand_recommended": True}),               # 100
        _score({"topic": "A", "engine": "web_proxy", "method": "web_proxy",
                "answer_text": "Deputy and Homebase only.", "cited_domains": ["deputy.com"]}),  # 0
    ]
    rows, program = gv.aggregate(scored, CFG)
    assert len(rows) == 1
    assert rows[0]["topic"] == "A"
    assert rows[0]["score"] == 50.0                        # (100 + 0) / 2
    assert program["topics_tracked"] == 1
    assert program["overall_visibility"] == 50.0
    assert 0.0 <= program["avg_share_of_voice"] <= 100.0


# ---- snapshot diffing ----

def test_diff_topics_reports_deltas_vs_prior():
    current = [{"topic": "A", "score": 100.0}, {"topic": "B", "score": 40.0}]
    prior = {"program": {"overall_visibility": 30.0},
             "topics": [{"topic": "A", "score": 47.0}, {"topic": "B", "score": 40.0}]}
    diff = gv.diff_topics(current, prior)
    deltas = {d["topic"]: d["delta"] for d in diff["topic_deltas"]}
    assert deltas["A"] == 53.0
    assert deltas["B"] == 0.0
    assert diff["prior_overall"] == 30.0


def test_diff_topics_none_when_no_prior():
    assert gv.diff_topics([{"topic": "A", "score": 1.0}], None) is None


# ---- snapshot IO (isolated to tmp) ----

def test_save_and_latest_snapshot_roundtrip(tmp_path, monkeypatch):
    monkeypatch.setattr(gv, "STATE_DIR", str(tmp_path))
    gv.save_snapshot("acme.com", {"program": {"overall_visibility": 10.0}, "topics": []}, "first")
    gv.save_snapshot("acme.com", {"program": {"overall_visibility": 88.0}, "topics": []}, "second")
    latest = gv.latest_prior_snapshot("acme.com")
    assert latest["program"]["overall_visibility"] == 88.0
