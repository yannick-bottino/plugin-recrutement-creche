#!/usr/bin/env python3
"""Fait pointer l'installation du plugin vers un autre dépôt GitHub (fork, copie, nouveau nom).

    python outils/renommer_depot.py proprietaire/depot            # remplace l'adresse actuelle
    python outils/renommer_depot.py proprietaire/depot --simuler  # liste les changements sans rien écrire

L'adresse actuelle est lue dans recrutement-creche/.claude-plugin/plugin.json (champ repository).
Elle est remplacée dans tous les fichiers texte suivis par git (README, INSTALLER, CONTRIBUER, manifestes,
catalogues...), y compris dans les adresses github.com et raw.githubusercontent.com. Le dossier
telechargements/ est ensuite reconstruit par outils/construire.py.

Bibliothèque standard uniquement.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
MANIFESTE = RACINE / "recrutement-creche" / ".claude-plugin" / "plugin.json"
FORMAT = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})/[A-Za-z0-9._-]{1,100}$")
ADRESSE = re.compile(r"github\.com/([A-Za-z0-9-]+/[A-Za-z0-9._-]+?)(?:\.git)?/?$")
DOSSIERS_EXCLUS = ("telechargements/", ".git/")


def adresse_actuelle(manifeste: Path = MANIFESTE) -> str:
    """Renvoie « proprietaire/depot » d'après le champ repository du manifeste."""
    url = json.loads(manifeste.read_text(encoding="utf-8")).get("repository", "")
    m = ADRESSE.search(url)
    if not m:
        raise SystemExit(f"Adresse du dépôt introuvable dans {manifeste} (champ repository : « {url} »).")
    return m.group(1)


def fichiers_texte() -> list[Path]:
    """Fichiers suivis par git (ou, à défaut, tout le dossier), hors telechargements/."""
    try:
        sortie = subprocess.run(["git", "ls-files"], cwd=RACINE, capture_output=True, text=True, check=True).stdout
        chemins = [RACINE / l for l in sortie.splitlines() if l]
    except (OSError, subprocess.CalledProcessError):
        chemins = [p for p in RACINE.rglob("*") if ".git" not in p.parts]
    return [p for p in chemins if p.is_file() and not p.relative_to(RACINE).as_posix().startswith(DOSSIERS_EXCLUS)]


def motif(ancienne: str) -> re.Pattern:
    """L'adresse seule, pas comme fragment d'un nom plus long."""
    return re.compile(r"(?<![A-Za-z0-9_.-])" + re.escape(ancienne) + r"(?![A-Za-z0-9_-])")


def chercher(ancienne: str) -> dict[Path, tuple[str, int]]:
    """{fichier: (texte, nombre d'occurrences)} pour les fichiers texte qui contiennent l'adresse."""
    m = motif(ancienne)
    trouves = {}
    for f in fichiers_texte():
        try:
            texte = f.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        n = len(m.findall(texte))
        if n:
            trouves[f] = (texte, n)
    return trouves


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("depot", help="nouvelle adresse, au format proprietaire/depot")
    parser.add_argument("--simuler", action="store_true", help="lister les changements sans rien écrire")
    args = parser.parse_args(argv)

    nouvelle = args.depot.strip()
    if not FORMAT.match(nouvelle):
        print(f"Format invalide : « {nouvelle} ». Attendu : proprietaire/depot (par exemple ma-creche/plugin-recrutement).")
        return 2
    ancienne = adresse_actuelle()
    if nouvelle == ancienne:
        print(f"Le dépôt est déjà {ancienne}. Rien à faire.")
        return 0

    trouves = chercher(ancienne)
    total = sum(n for _, n in trouves.values())
    verbe = "à remplacer" if args.simuler else "remplacées"
    print(f"{ancienne}  ->  {nouvelle}")
    for f, (_, n) in sorted(trouves.items()):
        print(f"  {f.relative_to(RACINE).as_posix()} : {n} occurrence(s)")
    print(f"{total} occurrence(s) {verbe} dans {len(trouves)} fichier(s).")
    if args.simuler:
        print("Simulation : rien n'a été écrit.")
        return 0
    if not trouves:
        print("Aucune occurrence trouvée : rien n'a été écrit.")
        return 1

    m = motif(ancienne)
    for f, (texte, _) in trouves.items():
        f.write_text(m.sub(lambda _: nouvelle, texte), encoding="utf-8", newline="")

    print("Reconstruction des fichiers à télécharger...")
    subprocess.run([sys.executable, str(RACINE / "outils" / "construire.py")], check=True)
    print(f"""
Étapes suivantes :
  1. Vérifier : python -m pytest tests
  2. Relire les changements : git diff
  3. Les publier : git checkout -b adresse-du-depot, git add -A, git commit, puis ouvrir une pull request
     (voir CONTRIBUER.md).
  4. Installer depuis votre dépôt : claude plugin marketplace add {nouvelle}
""")
    return 0


if __name__ == "__main__":
    sys.exit(main())
