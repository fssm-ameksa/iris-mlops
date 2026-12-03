import pytest
from fastapi.testclient import TestClient

import train


@pytest.fixture(scope="session")
def modele(tmp_path_factory):
    dossier = tmp_path_factory.mktemp("model")
    metriques = train.entrainer(dossier)
    return dossier, metriques


@pytest.fixture
def client(modele, monkeypatch):
    from app import main

    monkeypatch.setattr(main, "MODEL_PATH", modele[0] / "iris.joblib")
    monkeypatch.setattr(main, "_model", None)
    return TestClient(main.app)
