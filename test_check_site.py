# test_check_site.py: checks that check_site() tells the truth.
# No test here visits a real website. We use a pretend one instead,
# so the tests are fast and still work without internet.

import requests

import check_site


# A pretend answer from a website, with any status number we want.
def fake_answer(status):
    answer = requests.Response()
    answer.status_code = status
    return answer


# A site that answers 200 is up.
def test_good_site_is_up(monkeypatch):
    monkeypatch.setattr(requests, "get", lambda url, timeout: fake_answer(200))

    result = check_site.check_site("https://good.example")

    assert result["ok"] is True
    assert result["status"] == 200
    assert result["error"] is None


# A site that answers 500 is down, even though it answered.
def test_broken_site_is_down(monkeypatch):
    monkeypatch.setattr(requests, "get", lambda url, timeout: fake_answer(500))

    result = check_site.check_site("https://broken.example")

    assert result["ok"] is False
    assert result["status"] == 500
    assert result["error"] == "HTTP 500"


# A site that never answers is down, and the program does not crash.
def test_slow_site_is_down(monkeypatch):
    def never_answers(url, timeout):
        raise requests.exceptions.Timeout()

    monkeypatch.setattr(requests, "get", never_answers)

    result = check_site.check_site("https://slow.example")

    assert result["ok"] is False
    assert result["status"] is None
    assert result["error"] == "Timeout"
