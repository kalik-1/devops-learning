import os
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

for k in ("DB_USER", "DB_PASSWORD", "DB_ADDR", "DB_NAME", "SERVER_ADDR"):
    os.environ.setdefault(k, "test")
os.environ.setdefault("DB_PORT", "5432")
os.environ.setdefault("SERVER_PORT", "8000")

from user_backend.__main__ import app
from user_backend.db import session as db
from user_backend.models.base import Base

db.engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
db._session = sessionmaker(autocommit=False, autoflush=False, bind=db.engine)
Base.metadata.create_all(bind=db.engine)

client = TestClient(app)
URL = "/api/v1/users"


def test_crud():
    # Create
    assert client.post(f"{URL}/", json={"name": "Kaban", "age": 25, "male": True}).status_code == 201
    # Read
    assert client.get(f"{URL}/1").json()["name"] == "Kaban"
    assert client.get(f"{URL}/999").status_code == 404
    # Update
    assert client.put(f"{URL}/1", json={"name": "Koban III"}).status_code == 204
    assert client.get(f"{URL}/1").json()["name"] == "Koban III"
    # Delete
    assert client.delete(URL, params={"user_id": 1}).status_code == 204
    assert client.get(f"{URL}/1").status_code == 404
