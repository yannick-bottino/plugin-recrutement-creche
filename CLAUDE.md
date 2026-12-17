# CLAUDE.md

Plugin open source de recrutement des familles pour une crèche, installable directement depuis ce dépôt dans
Claude (Code, Cowork) et dans ChatGPT ou Codex. Il se configure en conversation : les paramètres vivent dans une
table Airtable `Paramètres`, lue au début de chaque tâche. Ce fichier sert à faire évoluer le plugin.

## Structure

- `recrutement-creche/` : le plugin (seul dossier installé). Manifestes `.claude-plugin/plugin.json` et
  `.codex-plugin/plugin.json`, connecteurs OpenAI `.app.json`, `skills/`, `commands/`, `hooks/` (confirmation avant envoi, Claude Code), `dashboard/`,
  `GUIDE-CONNECTEURS.md`.
- `.claude-plugin/marketplace.json` et `.agents/plugins/marketplace.json` : catalogues Claude et Codex.
- `INSTALLER.md` : marche à suivre lue par l'assistant quand on lui donne le lien du dépôt.
- `telechargements/` : archive du plugin et pack « ChatGPT sans plugin », produits par `outils/construire.py`.
- `docs/CONVENTIONS-MODELE.md` : règles d'écriture.

## Règles

- Lire `docs/CONVENTIONS-MODELE.md` avant de modifier `recrutement-creche/`.
- Toute valeur propre à une crèche ou à une personne s'écrit `{{section.cle}}` et doit figurer dans
  `recrutement-creche/skills/configuration/references/parametres.md` (dictionnaire unique, avec la question à
  poser). Jamais de `{{…}}` dans un frontmatter.
- Chaque skill ou commande qui utilise un paramètre commence par le bloc « Paramètres » qui renvoie au skill
  `configuration`.
- Aucune donnée réelle de famille, d'enfant, de salarié, aucun identifiant réel (Airtable, Gmail, Drive).
- Aucun nom d'outil propre à une plateforme dans les skills et commandes : décrire l'action.
- Le plugin prépare des brouillons ; il n'envoie rien sans accord explicite.
- Pas de tiret cadratin ni demi-cadratin.
- Monter la version dans les deux manifestes et le catalogue Claude à chaque publication.
- Contribuer : travailler sur une branche et ouvrir une pull request, jamais de push direct sur `main` ; voir
  `CONTRIBUER.md`.

## Commandes

- Tests : `python -m pytest tests`
- Après toute modification de `recrutement-creche/` : `python outils/construire.py` (le test
  `test_telechargements_a_jour` échoue sinon).
- Validation Claude : `claude plugin validate .` et `claude plugin validate recrutement-creche`.
- Fork sous une autre adresse : `python outils/renommer_depot.py proprietaire/depot` (option `--simuler` pour voir
  sans écrire).

## Formats cibles

- Claude : `.claude-plugin/plugin.json`, `commands/`, `skills/`, catalogue `.claude-plugin/marketplace.json`.
- OpenAI (Codex et ChatGPT) : `.codex-plugin/plugin.json` (champs `skills`, `apps`, `interface`),
  `.app.json` qui déclare les connecteurs officiels, catalogue `.agents/plugins/marketplace.json`. Référence :
  dépôt public `openai/plugins` (dossier `.agents/skills/plugin-creator`).
- Projet ChatGPT : `instructions.md` (8000 caractères au plus) et 20 fichiers de connaissance au plus.
