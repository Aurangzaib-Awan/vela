# tests/test_jsearch.py

"""
Purpose : Check the JSearch client sends the right request and unpacks jobs, without spending quota.

Contents :

* function(test_search_returns_jobs) : search() calls search-v2 with key + params, returns data.jobs

"""

import httpx
import pytest

from app.jobs.sources import jsearch


# test_search_returns_jobs
def test_search_returns_jobs(monkeypatch: pytest.MonkeyPatch) -> None:
    """Fake the HTTP call and check request and result."""

    calls = {}

    def fake_get(url: str, params: dict, headers: dict, timeout: int) -> httpx.Response:
        calls.update(url=url, params=params, headers=headers)
        body = {"status": "OK", "data": {"jobs": [{"job_title": "AI Engineer"}], "cursor": None}}

        return httpx.Response(200, json=body, request=httpx.Request("GET", url))

    monkeypatch.setenv("RAPIDAPI_KEY", "test-key")
    monkeypatch.setattr(jsearch.httpx, "get", fake_get)

    jobs = jsearch.search("AI engineer in Pakistan")

    assert jobs == [{"job_title": "AI Engineer"}]
    assert calls["url"].endswith("/search-v2")
    assert calls["params"]["country"] == "pk"
    assert calls["headers"]["X-RapidAPI-Key"] == "test-key"
