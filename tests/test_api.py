SETOSA = {"sepal_length": 5.1, "sepal_width": 3.5, "petal_length": 1.4, "petal_width": 0.2}
VIRGINICA = {"sepal_length": 6.7, "sepal_width": 3.0, "petal_length": 5.8, "petal_width": 2.2}


def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_predict_setosa(client):
    r = client.post("/predict", json=SETOSA)
    assert r.status_code == 200
    assert r.json()["espece"] == "setosa"


def test_predict_virginica(client):
    r = client.post("/predict", json=VIRGINICA)
    assert r.json()["espece"] == "virginica"


def test_mesure_negative_refusee(client):
    r = client.post("/predict", json={**SETOSA, "petal_width": -1})
    assert r.status_code == 422
