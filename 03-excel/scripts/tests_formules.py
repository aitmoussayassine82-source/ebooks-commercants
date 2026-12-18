"""Régénère les 8 fichiers Excel du pack Snack et vérifie qu'aucune formule n'est en erreur.

Usage : python3 03-excel/scripts/tests_formules.py
"""
import json
import subprocess
import sys
from pathlib import Path

ICI = Path(__file__).parent
SORTIE = ICI.parent / "sortie" / "snack"
RECALC = "/mnt/skills/public/xlsx/scripts/recalc.py"

ok = True
for script in sorted(ICI.glob("generer_0*.py")):
    subprocess.run([sys.executable, str(script)], check=True, capture_output=True)
for f in sorted(SORTIE.glob("*.xlsx")):
    res = subprocess.run([sys.executable, RECALC, str(f), "120"], capture_output=True, text=True)
    r = json.loads(res.stdout)
    statut = r.get("status", "échec")
    print(f"{f.name:32} {statut:8} {r.get('total_formulas', '?'):>5} formules, {r.get('total_errors', '?')} erreur(s)")
    ok = ok and statut == "success"
print("TOUT EST BON" if ok else "IL Y A DES ERREURS")
sys.exit(0 if ok else 1)
