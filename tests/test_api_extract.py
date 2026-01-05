from fastapi.testclient import TestClient
from app.main import app
import os
import pytest

client = TestClient(app)

def test_extract_default_pdf():
    # Ensure the default file exists; if not, skip or fail
    if not os.path.exists("./local_storage/default_acord_140.pdf"):
        pytest.skip("Default PDF not found")

    response = client.post("/extract", json={})
    
    assert response.status_code == 200
    data = response.json()
    
    assert "filename" in data
    assert "acord_data" in data
    acord = data["acord_data"]
    
    # Check structure
    assert "agency_name" in acord
    if acord["agency_name"]:
        assert "value" in acord["agency_name"]
        assert "confidence_score" in acord["agency_name"]
        assert 0.0 <= acord["agency_name"]["confidence_score"] <= 1.0

def test_extract_missing_file():
    response = client.post("/extract", json={"filename": "./non_existent.pdf"})
    assert response.status_code == 404

def test_extract_explicit_filename():
    if not os.path.exists("./local_storage/default_acord_140.pdf"):
        pytest.skip("Default PDF not found")
        
    response = client.post("/extract", json={"filename": "./local_storage/default_acord_140.pdf"})
    assert response.status_code == 200
    assert response.json()["filename"] == "./local_storage/default_acord_140.pdf"
