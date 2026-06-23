from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_document_type_list_endpoint_exists():
    response = client.get("/document-types/all")

    assert response.status_code == 200
