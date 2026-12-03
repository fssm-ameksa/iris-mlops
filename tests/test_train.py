def test_exactitude_minimale(modele):
    _, m = modele
    assert m["accuracy"] >= 0.90, f"exactitude trop faible : {m['accuracy']}"


def test_fichiers_ecrits(modele):
    dossier, _ = modele
    assert (dossier / "iris.joblib").exists()
    assert (dossier / "metrics.json").exists()
