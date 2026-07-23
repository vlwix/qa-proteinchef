"""Shared pytest fixtures for ProteinChef course.

Fill in fixtures as you progress through labs 9+.
See lab_09 for client and sample_recipe_payload examples.
"""

import pytest

from fastapi.testclient import TestClient
from app.main import app

@pytest.fixture(scope="module")
def client():
    return TestClient(app)
