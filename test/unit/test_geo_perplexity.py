"""
Deterministic unit tests for scripts/geo_perplexity.py — the optional Perplexity
helper. No network: we test citation parsing, key loading, and the clean no-key
fallback (exit code 2). The actual API call is not exercised.
"""

import os
import subprocess
import sys
from pathlib import Path

import geo_perplexity as gp

SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "geo_perplexity.py"


# ---- citation parsing ----

def test_hosts_from_citations_list_strips_scheme_and_www():
    hosts = gp.hosts_from_citations({"citations": ["https://www.deputy.com/x", "http://acme.com"]})
    assert hosts == ["deputy.com", "acme.com"]


def test_hosts_from_search_results():
    hosts = gp.hosts_from_citations({"search_results": [{"url": "https://homebase.com/a"}]})
    assert hosts == ["homebase.com"]


def test_hosts_dedup_and_order_preserved():
    payload = {
        "citations": ["https://deputy.com/a", "https://deputy.com/b"],
        "search_results": [{"url": "https://acme.com/x"}],
    }
    assert gp.hosts_from_citations(payload) == ["deputy.com", "acme.com"]


def test_hosts_empty_when_no_sources():
    assert gp.hosts_from_citations({}) == []


# ---- key loading ----

def test_load_api_key_from_env(monkeypatch):
    monkeypatch.setenv("PERPLEXITY_API_KEY", "pplx-test")
    assert gp.load_api_key() == "pplx-test"


def test_load_api_key_none_when_absent(tmp_path, monkeypatch):
    monkeypatch.delenv("PERPLEXITY_API_KEY", raising=False)
    monkeypatch.setenv("HOME", str(tmp_path))   # no ~/.pinpoint/.env
    monkeypatch.chdir(tmp_path)                  # no ./.env
    assert gp.load_api_key() is None


# ---- CLI no-key fallback ----

def test_cli_exits_2_without_key(tmp_path):
    env = {k: v for k, v in os.environ.items() if k != "PERPLEXITY_API_KEY"}
    env["HOME"] = str(tmp_path)
    proc = subprocess.run(
        [sys.executable, str(SCRIPT), "--prompt", "best scheduling software"],
        cwd=str(tmp_path), env=env, capture_output=True, text=True, timeout=30,
    )
    assert proc.returncode == 2
    assert "api key not found" in proc.stderr.lower()


def test_cli_errors_without_prompts(tmp_path):
    env = {k: v for k, v in os.environ.items() if k != "PERPLEXITY_API_KEY"}
    env["HOME"] = str(tmp_path)
    proc = subprocess.run(
        [sys.executable, str(SCRIPT)],
        cwd=str(tmp_path), env=env, capture_output=True, text=True, timeout=30,
    )
    assert proc.returncode != 0   # argparse/None-prompts error before key check
