"""Regression tests for requests that previously returned HTTP 500."""

import pytest

from app import app

VALID = {"N": 90, "P": 42, "K": 43, "temperature": 20.8, "humidity": 82, "ph": 6.5, "rainfall": 202.9}


@pytest.mark.parametrize("body", [5, "nitrogen", ["n"], True])
def test_non_object_body_is_rejected(body):
    assert app.test_client().post("/api/predict", json=body).status_code == 400


def test_huge_integer_is_rejected():
    body = {**VALID, "N": 10**400}
    assert app.test_client().post("/api/predict", json=body).status_code == 400
