"""Entraîne un arbre de décision sur le jeu Iris et enregistre le modèle et ses métriques."""
import json
import os
from pathlib import Path

import joblib
from sklearn.datasets import load_iris
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

MAX_DEPTH = 3
SORTIE = Path(os.getenv("MODEL_DIR", "model"))


def entrainer(sortie: Path = SORTIE, max_depth: int = MAX_DEPTH) -> dict:
    iris = load_iris()
    X_train, X_test, y_train, y_test = train_test_split(
        iris.data, iris.target, test_size=0.3, random_state=42, stratify=iris.target
    )
    clf = DecisionTreeClassifier(max_depth=max_depth, random_state=42)
    clf.fit(X_train, y_train)
    y_pred = clf.predict(X_test)

    classes = [str(c) for c in iris.target_names]
    metriques = {
        "modele": "DecisionTreeClassifier",
        "max_depth": max_depth,
        "accuracy": round(float(accuracy_score(y_test, y_pred)), 4),
        "n_test": len(y_test),
        "classes": classes,
        "confusion": confusion_matrix(y_test, y_pred).tolist(),
    }
    sortie.mkdir(parents=True, exist_ok=True)
    joblib.dump({"model": clf, "classes": classes}, sortie / "iris.joblib")
    (sortie / "metrics.json").write_text(
        json.dumps(metriques, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return metriques


if __name__ == "__main__":
    m = entrainer()
    print(f"Modèle : {m['modele']} (max_depth={m['max_depth']})")
    print(f"Exactitude sur {m['n_test']} fleurs de test : {m['accuracy']:.2%}")
    print(f"Fichiers écrits dans {SORTIE}/ : iris.joblib, metrics.json")
