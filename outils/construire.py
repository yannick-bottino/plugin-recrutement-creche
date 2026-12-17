#!/usr/bin/env python3
"""Construit les fichiers à télécharger à partir du dossier du plugin.

    python outils/construire.py            # reconstruit telechargements/
    python outils/construire.py --verifier # échoue si telechargements/ n'est pas à jour

Produit :
    telechargements/recrutement-creche.plugin   archive du plugin (Claude Cowork, ChatGPT, Codex)
    telechargements/recrutement-creche.zip      la même archive, extension .zip
    telechargements/chatgpt-sans-plugin/        instructions et fichiers de connaissance pour un projet
                                                ChatGPT ou un GPT, quand les plugins ne sont pas disponibles

Les archives sont reproductibles (dates fixes, ordre trié) pour que --verifier soit fiable.
Bibliothèque standard uniquement.
"""
from __future__ import annotations

import argparse
import io
import re
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
PLUGIN = RACINE / "recrutement-creche"
SORTIE = RACINE / "telechargements"
DATE_FIXE = (2026, 1, 1, 0, 0, 0)
IGNORES = {"__pycache__", ".DS_Store", "index.html"}

INSTRUCTIONS_CHATGPT = """Tu es l'assistant de recrutement des familles d'une crèche. Tu aides la personne responsable du recrutement : mails des familles, fiches dans Airtable, rendez-vous 1, 2 et 3, dossiers d'inscription, effectifs.

Les fichiers du projet sont ta procédure. Le fichier 01 (configuration) passe avant tout : au début de chaque conversation, applique sa section A pour charger les paramètres de la crèche depuis la table Airtable « Paramètres ». Dans les fichiers, `{{clé}}` désigne la valeur de cette table. Si la table n'existe pas, propose de lancer la configuration (sections B à E du fichier 01) et guide la personne pas à pas.

Pour toute autre demande, lis la partie du fichier 02 (recrutement-workflow) qui la couvre, puis la référence qu'il cite. Le fichier « procedures » décrit les procédures pas à pas (traiter un mail, trier les mails, chercher une famille, état du recrutement, configurer).

Outils : connecteurs Airtable, Gmail, Google Drive et Google Agenda. S'il en manque un, dis-le, explique comment l'activer et n'invente aucune donnée.

Règles fermes, toujours :
1. Avant de classer un mail, cherche une urgence (enfant, plainte, échéance CAF, PMI ou administrative). Si oui : écris [URGENT], résume en trois lignes, n'agis pas.
2. Croise Airtable et Gmail avant d'agir. Cherche une famille par le prénom de l'enfant ET les noms des parents, en regardant expéditeur, copies et destinataires.
3. Désigne une famille par « prénom de l'enfant (parent1/parent2) », jamais par le nom de famille seul.
4. Tu rédiges, tu présentes, tu crées le brouillon dans le bon fil Gmail. Tu n'envoies qu'après un « envoie » explicite. Si tu ne peux pas envoyer, la personne envoie depuis Gmail.
5. N'écris jamais les champs formule d'Airtable. N'invente aucune date, aucun nom, aucun montant. Ne supprime ni ne fusionne rien sans accord.
"""


def fichiers_plugin():
    for f in sorted(PLUGIN.rglob("*")):
        if f.is_file() and not (set(f.parts) & IGNORES):
            yield f


def archive_octets() -> bytes:
    tampon = io.BytesIO()
    with zipfile.ZipFile(tampon, "w", zipfile.ZIP_DEFLATED) as z:
        for f in fichiers_plugin():
            info = zipfile.ZipInfo(f.relative_to(PLUGIN).as_posix(), DATE_FIXE)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, f.read_bytes())
    return tampon.getvalue()


def sans_frontmatter(texte: str) -> str:
    if texte.startswith("---"):
        fin = texte.find("\n---", 3)
        if fin != -1:
            return texte[fin + 4:].lstrip("\n")
    return texte


def langage_courant(texte: str) -> str:
    """Un projet ChatGPT n'a ni commandes « /plugin:commande » ni variable $ARGUMENTS."""
    texte = re.sub(r"`?/recrutement-creche:([a-z0-9-]+)`?", r"la procédure « \1 »", texte)
    return texte.replace("$ARGUMENTS", "la demande de l'utilisateur")


def pack_chatgpt() -> dict[str, str]:
    """Renvoie {nom de fichier: contenu}. La configuration passe en premier."""
    ordre = ["configuration", "recrutement-workflow", "verification-dossier", "archivage-dossier", "rdv2-reservation-email"]
    skills = [PLUGIN / "skills" / n for n in ordre if (PLUGIN / "skills" / n).is_dir()]
    skills += [p for p in sorted((PLUGIN / "skills").iterdir()) if p.is_dir() and p not in skills]
    pack = {"instructions.md": INSTRUCTIONS_CHATGPT}
    for i, skill in enumerate(skills, start=1):
        morceaux = [f"# Skill : {skill.name}\n\n", sans_frontmatter((skill / "SKILL.md").read_text(encoding="utf-8"))]
        for ref in sorted((skill / "references").glob("*.md")) if (skill / "references").is_dir() else []:
            morceaux += [f"\n\n---\n\n# Référence : {skill.name}/references/{ref.name}\n\n", ref.read_text(encoding="utf-8")]
        pack[f"connaissances/{i:02d}-{skill.name}.md"] = langage_courant("".join(morceaux))
    procedures = ["# Procédures (équivalent des commandes du plugin)\n"]
    for cmd in sorted((PLUGIN / "commands").glob("*.md")):
        procedures += [f"\n\n---\n\n## Procédure « {cmd.stem} »\n\n", sans_frontmatter(cmd.read_text(encoding="utf-8"))]
    pack[f"connaissances/{len(skills) + 1:02d}-procedures.md"] = langage_courant("".join(procedures))
    pack[f"connaissances/{len(skills) + 2:02d}-connecteurs.md"] = (PLUGIN / "GUIDE-CONNECTEURS.md").read_text(encoding="utf-8")
    return pack


def construire(dest: Path) -> None:
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    octets = archive_octets()
    (dest / "recrutement-creche.plugin").write_bytes(octets)
    (dest / "recrutement-creche.zip").write_bytes(octets)
    for nom, contenu in pack_chatgpt().items():
        cible = dest / "chatgpt-sans-plugin" / nom
        cible.parent.mkdir(parents=True, exist_ok=True)
        cible.write_text(contenu, encoding="utf-8", newline="\n")


def differences(a: Path, b: Path) -> list[str]:
    noms = {p.relative_to(a) for p in a.rglob("*") if p.is_file()} | {p.relative_to(b) for p in b.rglob("*") if p.is_file()}
    return sorted(str(n) for n in noms if not (a / n).is_file() or not (b / n).is_file() or (a / n).read_bytes() != (b / n).read_bytes())


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--verifier", action="store_true", help="vérifier sans écrire")
    args = parser.parse_args(argv)
    if args.verifier:
        with tempfile.TemporaryDirectory() as tmp:
            construire(Path(tmp))
            ecarts = differences(Path(tmp), SORTIE) if SORTIE.exists() else ["telechargements/ absent"]
        if ecarts:
            print("telechargements/ n'est pas à jour : lancer python outils/construire.py\n  " + "\n  ".join(ecarts))
            return 1
        print("telechargements/ est à jour.")
        return 0
    construire(SORTIE)
    print(f"Fichiers construits dans {SORTIE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
