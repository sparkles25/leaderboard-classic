import os
from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

os.environ["DATABASE_URL"] = "sqlite+pysqlite:///:memory:"
os.environ["REDIS_URL"] = "redis://localhost:6379/0"

from app import models  # noqa: F401, E402
from app.db import Base, get_db  # noqa: E402
from app.main import app  # noqa: E402


class FakeRedis:
    def __init__(self) -> None:
        self.scores: dict[str, float] = {}

    def zincrby(self, key: str, amount: int, member: str) -> float:
        composite_key = f"{key}:{member}"
        self.scores[composite_key] = self.scores.get(composite_key, 0.0) + amount
        return self.scores[composite_key]


engine = create_engine(
    "sqlite+pysqlite:///:memory:",
    connect_args={"check_same_thread": False},
    future=True,
)
TestingSessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, class_=Session)
Base.metadata.create_all(bind=engine)


@pytest.fixture(autouse=True)
def patch_redis(monkeypatch):
    monkeypatch.setattr("app.services.score_service.redis_client", FakeRedis())


@pytest.fixture()
def db_session() -> Generator[Session, None, None]:
    connection = engine.connect()
    transaction = connection.begin()
    session = TestingSessionLocal(bind=connection)
    try:
        yield session
    finally:
        session.close()
        transaction.rollback()
        connection.close()


@pytest.fixture()
def client(db_session: Session) -> Generator[TestClient, None, None]:
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
