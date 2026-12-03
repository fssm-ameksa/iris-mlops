# iris-mlops

Application fil rouge du chapitre « GitHub Actions pas à pas » (Mundiapolis, Cloud Computing et Déploiement IA).

- `train.py` : entraîne un arbre de décision sur le jeu Iris → `model/iris.joblib` + `model/metrics.json`
- `app/main.py` : API FastAPI (`GET /health`, `POST /predict`)
- `report.py` : page de rapport → `site/index.html` (publiée sur GitHub Pages)
- `tests/` : tests pytest (qualité du modèle + API)

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements-dev.txt
python train.py
pytest
uvicorn app.main:app --port 8000
```
