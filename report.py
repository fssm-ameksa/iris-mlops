"""Construit site/index.html : une page de rapport sur le modèle, publiée sur GitHub Pages."""
import json
import os
from datetime import datetime, timezone
from html import escape
from pathlib import Path

MODEL_DIR = Path(os.getenv("MODEL_DIR", "model"))
SITE = Path("site")


def construire() -> Path:
    m = json.loads((MODEL_DIR / "metrics.json").read_text(encoding="utf-8"))
    commit = os.getenv("GITHUB_SHA", "local")[:7]
    run = os.getenv("GITHUB_RUN_NUMBER", "-")
    date = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    entete = "".join(f"<th>{escape(c)}</th>" for c in m["classes"])
    lignes = "".join(
        f"<tr><th>{escape(c)}</th>" + "".join(f"<td>{v}</td>" for v in ligne) + "</tr>"
        for c, ligne in zip(m["classes"], m["confusion"])
    )
    html = f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Rapport du modèle Iris</title>
<style>
body {{ font-family: Arial, sans-serif; color: #334155; max-width: 760px; margin: 40px auto; }}
h1 {{ color: #0F6B7E; border-bottom: 3px solid #137A8B; padding-bottom: 8px; }}
.kpi {{ font-size: 42px; color: #16A34A; font-weight: bold; }}
table {{ border-collapse: collapse; margin-top: 12px; }}
th, td {{ border: 1px solid #cbd5e1; padding: 8px 14px; text-align: center; }}
th {{ background: #0F6B7E; color: #fff; }}
.meta {{ color: #64748b; font-size: 14px; }}
</style></head><body>
<h1>Rapport du modèle Iris</h1>
<p>Modèle : <b>{escape(m["modele"])}</b> (max_depth = {m["max_depth"]})</p>
<p>Exactitude sur {m["n_test"]} fleurs de test :</p>
<p class="kpi">{m["accuracy"]:.2%}</p>
<h2>Matrice de confusion</h2>
<p class="meta">Lignes : espèce réelle · colonnes : espèce prédite</p>
<table><tr><th></th>{entete}</tr>{lignes}</table>
<p class="meta">Commit {commit} · run n° {run} · généré le {date}</p>
</body></html>
"""
    SITE.mkdir(exist_ok=True)
    (SITE / "index.html").write_text(html, encoding="utf-8")
    (SITE / "metrics.json").write_text(json.dumps(m, indent=2), encoding="utf-8")
    return SITE / "index.html"


if __name__ == "__main__":
    print(f"Page écrite : {construire()}")
