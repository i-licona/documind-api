import uuid

from fastapi.testclient import TestClient

from app.domain.models.database.user import User
from app.infrastructure.database.database import SessionLocal
from app.main import app


client = TestClient(app)


def test_user_detail_endpoint_returns_user():
    email = f"crud-user-detail-{uuid.uuid4()}@example.com"

    user = client.post(
        "/users/create",
        json={
            "email": email,
            "password": "12345678",
            "full_name": "Crud User Detail"
        },
    )

    assert user.status_code == 200

    created_user = user.json()

    response = client.get(f"/users/{created_user['id']}")

    assert response.status_code == 200
    assert response.json()["id"] == created_user["id"]

    # cleanup
    db = SessionLocal()
    user_to_delete = db.query(User).filter(User.id == uuid.UUID(created_user["id"])).first()
    if user_to_delete:
        db.delete(user_to_delete)
        db.commit()
    db.close()
