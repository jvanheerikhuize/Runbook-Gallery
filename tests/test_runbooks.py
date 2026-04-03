"""
Runbook API Tests
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app


@pytest.fixture
def client():
    """Create test client"""
    return TestClient(app)


def test_health(client):
    """Test health endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_root(client):
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert "Welcome to Runbook Gallery API" in response.json()["message"]


def test_list_runbooks(client):
    """Test listing runbooks"""
    response = client.get("/api/v1/runbooks")
    assert response.status_code == 200
    assert "runbooks" in response.json()
