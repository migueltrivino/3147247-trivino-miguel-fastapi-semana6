import os
import pytest
from fastapi.testclient import TestClient
from importlib import reload

@pytest.fixture(scope="function")
def test_db_file(tmp_path, monkeypatch):
    # crear archivo temporal para la BD de pruebas
    dbf = str(tmp_path / "test_dance.sqlite")
    monkeypatch.setenv("DB_FILE", dbf)
    yield dbf

@pytest.fixture(scope="function")
def client(test_db_file):
    # importar app después de setear DB_FILE
    from app.main import app
    import app.db as dbmod
    reload(dbmod)
    import app.models as modelsmod
    modelsmod.Base.metadata.create_all(bind=dbmod.engine)
    client = TestClient(app)
    yield client
