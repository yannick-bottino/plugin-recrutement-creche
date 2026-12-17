"""Tests du plugin : installation directe depuis le dépôt, paramètres, fichiers à télécharger, anonymat.

Lancer : python -m pytest tests

Liste noire locale optionnelle : un fichier `.liste-noire.txt` à la racine (exclu du dépôt), un terme
par ligne, lignes `#` ignorées. Chaque terme est cherché en mot entier, sans tenir compte de la casse, dans
tous les fichiers suivis. On y met les noms réels à ne jamais publier, sans les écrire dans le dépôt.
Une ligne `vitrine: Terme` autorise ce terme dans README.md seulement (nom de la crèche d'origine, par
exemple) ; il reste interdit dans le plugin, l'archive et tous les autres fichiers.
"""
from __future__ import annotations

import importlib.util
import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parent.parent
PLUGIN = RACINE / "recrutement-creche"
NOM = "recrutement-creche"
DICTIONNAIRE = PLUGIN / "skills" / "configuration" / "references" / "parametres.md"
EXTENSIONS = {".md", ".json", ".html", ".py", ".txt", ".yaml", ".yml"}
CLE = re.compile(r"\{\{\s*([a-z0-9_]+\.[a-z0-9_]+)\s*\}\}")

spec = importlib.util.spec_from_file_location("construire", RACINE / "outils" / "construire.py")
construire = importlib.util.module_from_spec(spec)
sys.modules["construire"] = construire
spec.loader.exec_module(construire)


def fichiers_suivis():
    """Fichiers texte du dépôt, hors .git, caches et fichiers locaux ignorés."""
    try:
        sortie = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"],
                                cwd=RACINE, capture_output=True, text=True, check=True).stdout
        chemins = [RACINE / l for l in sortie.splitlines() if l]
    except (OSError, subprocess.CalledProcessError):
        chemins = [p for p in RACINE.rglob("*") if ".git" not in p.parts]
    return [p for p in chemins if p.is_file() and p.suffix in EXTENSIONS and p.exists()]


def fichiers_plugin(suffixes=EXTENSIONS):
    return [f for f in PLUGIN.rglob("*") if f.is_file() and f.suffix in suffixes and "__pycache__" not in f.parts]


def lire_json(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def cles_du_dictionnaire():
    return set(re.findall(r"^\| `([a-z0-9_]+\.[a-z0-9_]+)` \|", DICTIONNAIRE.read_text(encoding="utf-8"), re.M))


# ---------------------------------------------------------------- installation directe

def test_manifeste_claude():
    m = lire_json(PLUGIN / ".claude-plugin" / "plugin.json")
    assert m["name"] == NOM and m["license"] == "MIT"


def test_catalogue_claude_pointe_vers_le_plugin():
    c = lire_json(RACINE / ".claude-plugin" / "marketplace.json")
    entree = next(p for p in c["plugins"] if p["name"] == NOM)
    assert (RACINE / entree["source"]).resolve() == PLUGIN.resolve()


def test_manifeste_openai():
    m = lire_json(PLUGIN / ".codex-plugin" / "plugin.json")
    assert m["name"] == NOM
    for cle in ("skills", "apps"):
        assert (PLUGIN / m[cle]).exists(), cle
    prompts = m["interface"]["defaultPrompt"]
    assert len(prompts) <= 3 and all(len(p) <= 128 for p in prompts)
    apps = lire_json(PLUGIN / ".app.json")["apps"]
    assert {"gmail", "google-drive", "google-calendar", "airtable"} <= set(apps)


def test_catalogue_codex_pointe_vers_le_plugin():
    c = lire_json(RACINE / ".agents" / "plugins" / "marketplace.json")
    entree = next(p for p in c["plugins"] if p["name"] == NOM)
    assert entree["policy"]["installation"] and entree["policy"]["authentication"] and entree["category"]
    assert (RACINE / entree["source"]["path"]).resolve() == PLUGIN.resolve()
    assert PLUGIN.name == entree["name"], "Codex attend un dossier du même nom que le plugin"


def test_versions_alignees():
    versions = {
        lire_json(PLUGIN / ".claude-plugin" / "plugin.json")["version"],
        lire_json(PLUGIN / ".codex-plugin" / "plugin.json")["version"],
        next(p for p in lire_json(RACINE / ".claude-plugin" / "marketplace.json")["plugins"] if p["name"] == NOM)["version"],
    }
    assert len(versions) == 1, versions


# ---------------------------------------------------------------- paramètres

def test_chaque_cle_utilisee_est_dans_le_dictionnaire():
    connues = cles_du_dictionnaire()
    inconnues = {}
    for f in fichiers_plugin():
        if f == DICTIONNAIRE:
            continue
        for cle in CLE.findall(f.read_text(encoding="utf-8")):
            if cle not in connues:
                inconnues.setdefault(cle, set()).add(str(f.relative_to(RACINE)))
    assert not inconnues, f"Clés absentes de {DICTIONNAIRE.name} : {inconnues}"


def test_dictionnaire_sans_doublon():
    lignes = re.findall(r"^\| `([a-z0-9_]+\.[a-z0-9_]+)` \|", DICTIONNAIRE.read_text(encoding="utf-8"), re.M)
    assert len(lignes) == len(set(lignes))
    assert len(lignes) >= 40


def test_chaque_skill_et_commande_charge_les_parametres():
    oublis = []
    for f in list((PLUGIN / "skills").glob("*/SKILL.md")) + list((PLUGIN / "commands").glob("*.md")):
        if f.parent.name == "configuration" or f.stem == "configurer":
            continue
        texte = f.read_text(encoding="utf-8")
        if CLE.search(texte) and "skill `configuration`" not in texte:
            oublis.append(str(f.relative_to(RACINE)))
    assert not oublis, oublis


def test_pas_de_cle_dans_les_frontmatters():
    fautifs = []
    for f in list((PLUGIN / "skills").glob("*/SKILL.md")) + list((PLUGIN / "commands").glob("*.md")):
        m = re.match(r"---\n(.*?)\n---\n", f.read_text(encoding="utf-8"), re.S)
        if m and "{{" in m.group(1):
            fautifs.append(str(f.relative_to(RACINE)))
    assert not fautifs, "un frontmatter n'est jamais remplacé : " + ", ".join(fautifs)


def test_modeles_de_mails_complets():
    texte = (PLUGIN / "skills" / "configuration" / "references" / "modeles-mails.md").read_text(encoding="utf-8")
    schema = (PLUGIN / "skills" / "recrutement-workflow" / "references" / "airtable-schema.md").read_text(encoding="utf-8")
    attendus = re.findall(r"^\| ((?:Mail|Confirmation)[^|]*?) \| (?:Prospect|RDV \d|Inscription) \|", schema, re.M)
    assert len(attendus) == 6
    for nom in attendus:
        assert f"## {nom}" in texte, nom


# ---------------------------------------------------------------- fichiers à télécharger

def test_telechargements_a_jour():
    assert construire.main(["--verifier"]) == 0, "lancer : python outils/construire.py"


def test_archive_contient_les_deux_manifestes():
    with zipfile.ZipFile(RACINE / "telechargements" / "recrutement-creche.plugin") as z:
        noms = set(z.namelist())
    assert {".claude-plugin/plugin.json", ".codex-plugin/plugin.json", ".app.json",
            "skills/configuration/SKILL.md", "skills/recrutement-workflow/SKILL.md"} <= noms


def test_pack_chatgpt():
    pack = construire.pack_chatgpt()
    assert len(pack["instructions.md"]) <= 8000, "instructions d'un GPT : 8000 caractères au plus"
    connaissances = [n for n in pack if n.startswith("connaissances/")]
    assert 3 <= len(connaissances) <= 20, "un GPT accepte 20 fichiers au plus"
    assert sorted(connaissances)[0].endswith("01-configuration.md")
    for nom, texte in pack.items():
        assert "$ARGUMENTS" not in texte and f"/{NOM}:" not in texte, nom


# ---------------------------------------------------------------- qualité des skills

def skills():
    return sorted(p for p in (PLUGIN / "skills").iterdir() if p.is_dir())


@pytest.mark.parametrize("skill", skills(), ids=lambda p: p.name)
def test_frontmatter_des_skills(skill):
    m = re.match(r"---\n(.*?)\n---\n", (skill / "SKILL.md").read_text(encoding="utf-8"), re.S)
    assert m, "frontmatter YAML absent"
    nom = re.search(r"^name:\s*(\S+)", m.group(1), re.M)
    assert nom and nom.group(1) == skill.name
    desc = re.search(r"^description:\s*(.*?)(?=^\w+:|\Z)", m.group(1), re.M | re.S)
    assert desc and 20 <= len(desc.group(1).strip()) <= 1024


def test_liens_vers_les_references_existent():
    casses = []
    for f in fichiers_plugin({".md"}):
        for ref in re.findall(r"references/([A-Za-z0-9_.-]+\.md)", f.read_text(encoding="utf-8")):
            if not list((PLUGIN / "skills").glob(f"*/references/{ref}")):
                casses.append(f"{f.relative_to(RACINE)} -> references/{ref}")
    assert not casses, casses


def test_scripts_compilent():
    for f in list((PLUGIN / "skills").rglob("*.py")) + [RACINE / "outils" / "construire.py"]:
        compile(f.read_text(encoding="utf-8"), str(f), "exec")


# ---------------------------------------------------------------- anonymat

MOTIFS_INTERDITS = {
    "ID de base Airtable": r"\bapp(?!XXXX)[A-Za-z0-9]{14}\b",
    "ID de table Airtable": r"\btbl(?!XXXX)[A-Za-z0-9]{14}\b",
    "ID de champ Airtable": r"\bfld[A-Za-z0-9]{14}\b",
    "ID d'enregistrement Airtable": r"\brec[A-Za-z0-9]{14}\b",
    "ID de libellé Gmail": r"\bLabel_[0-9]{6,}\b",
    "ID d'agenda Google": r"[0-9a-f]{20,}@group\.calendar\.google\.com",
    "chemin de serveur": r"/home/[a-z]|~/\.h[e]rmes|\.config/gws",
    "tiret cadratin ou demi-cadratin": r"[\u2014\u2013]",
    "numéro de mobile": r"\b0[67](?![ .]?00[ .]?00[ .]?00[ .]?00\b)(?:[ .]?\d{2}){4}\b",
}
EMAILS_AUTORISES = re.compile(r"@(example\.(com|org|net|fr)|[a-z0-9-]+\.example\.(org|com))$", re.I)
EXCLUS = {"recrutement-creche/.app.json", "tests/test_modele.py"}
# L'adresse du dépôt public contient le compte GitHub de l'auteur : elle est retirée avant la liste noire.
def _nom_du_depot() -> str:
    """Nom du dépôt, lu dans le champ repository du manifeste (il change dans un fork renommé)."""
    url = lire_json(PLUGIN / ".claude-plugin" / "plugin.json")["repository"]
    return re.search(r"github\.com/[A-Za-z0-9_.-]+/([A-Za-z0-9_.-]+?)(?:\.git)?/?$", url).group(1)


ADRESSE_DEPOT = re.compile(r"[A-Za-z0-9_.-]+/" + re.escape(_nom_du_depot()))


def test_aucun_motif_interdit():
    trouves = []
    for f in fichiers_suivis():
        rel = f.relative_to(RACINE).as_posix()
        if rel in EXCLUS:
            continue
        texte = f.read_text(encoding="utf-8")
        for libelle, motif in MOTIFS_INTERDITS.items():
            for m in re.finditer(motif, texte):
                trouves.append(f"{rel} : {libelle} « {m.group(0)} »")
    assert not trouves, "\n".join(trouves)


def test_aucune_adresse_mail_reelle():
    trouves = []
    for f in fichiers_suivis():
        if f.relative_to(RACINE).as_posix() in EXCLUS:
            continue
        for adresse in re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}", f.read_text(encoding="utf-8")):
            if not EMAILS_AUTORISES.search(adresse):
                trouves.append(f"{f.relative_to(RACINE)} : {adresse}")
    assert not trouves, "\n".join(trouves)


def test_liste_noire_locale():
    chemin = RACINE / ".liste-noire.txt"
    if not chemin.exists():
        pytest.skip("pas de liste noire locale")
    lignes = [t.strip() for t in chemin.read_text(encoding="utf-8").splitlines() if t.strip() and not t.startswith("#")]
    vitrine = {t.split(":", 1)[1].strip() for t in lignes if t.lower().startswith("vitrine:")}
    termes = [t.split(":", 1)[1].strip() if t.lower().startswith("vitrine:") else t for t in lignes]
    fichiers = [f for f in fichiers_suivis() if f != chemin]
    with zipfile.ZipFile(RACINE / "telechargements" / "recrutement-creche.plugin") as z:
        contenus = {f"archive:{n}": z.read(n).decode("utf-8", "ignore") for n in z.namelist()}
    contenus.update({str(f.relative_to(RACINE)): f.read_text(encoding="utf-8") for f in fichiers})
    trouves = []
    for nom, texte in contenus.items():
        texte = ADRESSE_DEPOT.sub("", texte)
        for terme in termes:
            if terme in vitrine and nom == "README.md":
                continue
            if re.search(r"(?<!\w)" + re.escape(terme) + r"(?!\w)", texte, re.I):
                trouves.append(f"{nom} : {terme}")
    assert not trouves, "\n".join(trouves)


# ---------------------------------------------------------------- renommage du dépôt (fork)

def test_renommage_en_simulation_ne_touche_a_rien():
    avant = subprocess.run(["git", "status", "--porcelain"], cwd=RACINE, capture_output=True, text=True).stdout
    sortie = subprocess.run([sys.executable, str(RACINE / "outils" / "renommer_depot.py"), "autre-proprio/autre-depot", "--simuler"],
                            cwd=RACINE, capture_output=True, text=True)
    assert sortie.returncode == 0, sortie.stdout + sortie.stderr
    for fichier in ("README.md", "recrutement-creche/.claude-plugin/plugin.json", "recrutement-creche/.codex-plugin/plugin.json"):
        assert re.search(re.escape(fichier) + r" : [1-9]\d* occurrence", sortie.stdout), fichier
    assert "rien n'a été écrit" in sortie.stdout
    apres = subprocess.run(["git", "status", "--porcelain"], cwd=RACINE, capture_output=True, text=True).stdout
    assert avant == apres


def test_renommage_refuse_un_format_invalide():
    sortie = subprocess.run([sys.executable, str(RACINE / "outils" / "renommer_depot.py"), "pas-valide", "--simuler"],
                            cwd=RACINE, capture_output=True, text=True)
    assert sortie.returncode != 0


HOOKS = PLUGIN / "hooks" / "hooks.json"
ENVOIS = ["mcp__claude_ai_Gmail__send_email", "mcp__gmail__send_message", "mcp__claude_ai_Gmail__send_draft",
          "mcp__gmail__sendEmail", "mcp__Microsoft_365__outlook_send_mail", "mcp__Microsoft_365__outlook_send_draft_mail"]
LECTURES = ["mcp__claude_ai_Gmail__create_draft", "mcp__claude_ai_Gmail__search_threads", "mcp__gmail__list_labels",
            "mcp__gmail__list_sendas_aliases", "mcp__airtable__list_records", "mcp__slack__send_message", "Bash", "Read"]


def test_hook_envoi_demande_confirmation():
    """Le hook force une confirmation sur tout outil d'envoi de mail, et seulement sur eux."""
    entree = json.loads(HOOKS.read_text(encoding="utf-8"))["hooks"]["PreToolUse"][0]
    filtre = re.compile(entree["matcher"])
    assert [n for n in ENVOIS if not filtre.search(n)] == []
    assert [n for n in LECTURES if filtre.search(n)] == []
    assert [n for n in ENVOIS if not filtre.fullmatch(n)] == []
    sortie = subprocess.run(["bash", "-c", entree["hooks"][0]["command"]], input="{}", capture_output=True,
                            text=True, check=True).stdout
    decision = json.loads(sortie)["hookSpecificOutput"]
    assert decision["hookEventName"] == "PreToolUse"
    assert decision["permissionDecision"] == "ask"
