import requests
import pytest

from python_foundations.api_client import ApiClient, ApiError


class FakeResponse:
    def __init__(self, payload=None, error=None, invalid_json=False):
        self.payload = payload
        self.error = error
        self.invalid_json = invalid_json

    def raise_for_status(self):
        if self.error:
            raise self.error

    def json(self):
        if self.invalid_json:
            raise ValueError("not JSON")
        return self.payload


class FakeSession:
    def __init__(self, responses):
        self.responses = iter(responses)
        self.calls = []
        self.closed = False

    def get(self, url, params=None, timeout=None):
        self.calls.append({"url": url, "params": params, "timeout": timeout})
        response = next(self.responses)
        if isinstance(response, Exception):
            raise response
        return response

    def close(self):
        self.closed = True


def test_get_sends_parameters_and_timeout():
    session = FakeSession([FakeResponse({"id": 1})])
    client = ApiClient("https://example.test/api/", timeout=3, session=session)

    assert client.get("users", {"active": "true"}) == {"id": 1}
    assert session.calls == [
        {
            "url": "https://example.test/api/users",
            "params": {"active": "true"},
            "timeout": 3,
        }
    ]


def test_get_translates_server_error():
    response = FakeResponse(error=requests.HTTPError("500 Server Error"))
    client = ApiClient("https://example.test", session=FakeSession([response]))

    with pytest.raises(ApiError, match="request failed"):
        client.get("users")


def test_get_translates_timeout():
    client = ApiClient(
        "https://example.test", timeout=2, session=FakeSession([requests.Timeout()])
    )

    with pytest.raises(ApiError, match="timed out after 2 seconds"):
        client.get("users")


def test_get_rejects_invalid_json():
    client = ApiClient(
        "https://example.test", session=FakeSession([FakeResponse(invalid_json=True)])
    )

    with pytest.raises(ApiError, match="invalid JSON"):
        client.get("users")


def test_get_all_follows_pages_until_short_page():
    session = FakeSession(
        [
            FakeResponse({"items": [{"id": 1}, {"id": 2}]}),
            FakeResponse({"items": [{"id": 3}]}),
        ]
    )
    client = ApiClient("https://example.test", session=session)

    assert client.get_all("users", page_size=2) == [{"id": 1}, {"id": 2}, {"id": 3}]
    assert [call["params"]["page"] for call in session.calls] == [1, 2]


def test_context_manager_closes_session():
    session = FakeSession([])
    with ApiClient("https://example.test", session=session):
        pass
    assert session.closed
