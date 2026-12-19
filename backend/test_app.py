"""Tests for the Crossworder101 API.

Run from the backend folder:
    pip install pytest
    pytest test_app.py
"""
import pytest

from app import app, search_word


@pytest.fixture()
def client():
    app.config.update(TESTING=True)
    return app.test_client()


def test_home(client):
    response = client.get("/")
    assert response.status_code == 200


def test_find_horizontal_word(client):
    response = client.post("/find", json={"word": "CAT"})
    assert response.status_code == 200
    assert response.get_json()["positions"] == [[0, 0], [0, 1], [0, 2]]


def test_find_is_case_insensitive(client):
    response = client.post("/find", json={"word": "dog"})
    assert response.status_code == 200
    assert response.get_json()["positions"] == [[2, 0], [2, 1], [2, 2]]


def test_find_missing_word_returns_empty_positions(client):
    response = client.post("/find", json={"word": "ZEBRA"})
    assert response.status_code == 200
    assert response.get_json()["positions"] == []


@pytest.mark.parametrize(
    "payload",
    [
        {},                      # word missing entirely
        {"word": ""},            # empty word
        {"word": "   "},         # whitespace only
        {"word": 123},           # not a string
        {"word": "CAT!"},        # non-letter characters
        {"word": None},
    ],
)
def test_find_rejects_invalid_word(client, payload):
    response = client.post("/find", json=payload)
    assert response.status_code == 400
    assert "error" in response.get_json()


def test_find_rejects_non_json_body(client):
    response = client.post("/find", data="CAT", content_type="text/plain")
    assert response.status_code == 400


def test_search_word_empty_word_does_not_crash():
    assert search_word("") == {"word": "", "positions": []}


def test_search_word_supports_other_grid_sizes():
    grid = [["A", "B"], ["C", "D"]]
    assert search_word("BD", grid)["positions"] == [(0, 1), (1, 1)]
    assert search_word("CA", grid)["positions"] == [(1, 0), (0, 0)]
