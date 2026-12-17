# Plugin « Recrutement crèche » pour Claude et ChatGPT

Un assistant pour la personne qui gère le recrutement des familles d'une crèche. Il lit les mails de
recrutement, tient à jour la fiche de chaque famille dans Airtable, prépare les réponses dans Gmail, vérifie et
range les dossiers d'inscription dans Google Drive, et dit où en est chaque famille (RDV 1, 2 et 3, validation,
adaptation).

Il ne demande aucune compétence technique : l'assistant l'installe, puis vous pose ses questions et configure
tout lui-même.

## Démarrer en une phrase

Copiez cette phrase dans Claude ou dans ChatGPT :

> Installe le plugin https://github.com/yannick-bottino/plugin-recrutement-creche et lance la configuration.

L'assistant lit la marche à suivre du dépôt (`INSTALLER.md`) et vous guide. Selon votre application :

| Application | Ce qui se passe |
|---|---|
| **Claude Code** (terminal ou onglet Code de l'application) | Claude installe le plugin lui-même. Vous ouvrez une nouvelle conversation et tapez « lance la configuration ». |
| **Codex** (application ou terminal) | Codex ajoute le catalogue du dépôt. Vous cliquez sur « Installer » dans l'écran des plugins, puis la configuration démarre. |
| **Claude** (application, Cowork) | Vous téléchargez `telechargements/recrutement-creche.plugin` et l'importez dans l'écran des plugins (deux clics). Claude vous indique où. |
| **ChatGPT** (avec les plugins) | Vous téléchargez `telechargements/recrutement-creche.zip` et l'importez dans la page Plugins. Dans un espace d'entreprise, un administrateur peut devoir l'autoriser. |
| **ChatGPT sans plugins** | Vous créez un projet et y déposez les fichiers de `telechargements/chatgpt-sans-plugin/`. ChatGPT vous montre comment. |

Ensuite, la configuration prend une dizaine de minutes : l'assistant vérifie que Gmail, Google Drive, Google
Agenda et Airtable sont connectés, trouve ou crée la base Airtable, pose ses questions (votre nom, la crèche, les
adresses mail, les horaires des rendez-vous), puis crée les libellés Gmail et les dossiers Drive avec votre
accord.

## Au quotidien

Parlez normalement : « traite les nouveaux mails de recrutement », « où en est la promo en cours ? »,
« vérifie le dossier de Léo ». L'assistant prépare des brouillons ; **il n'envoie aucun mail sans votre accord
explicite**.

Quand quelqu'un d'autre reprend le recrutement, il installe le plugin et dit « je reprends le recrutement » :
seules ses informations personnelles sont demandées, le reste de la configuration est conservé.

## Ce dont vous avez besoin

- Un compte Claude ou ChatGPT.
- Le Gmail, le Google Drive et le Google Agenda utilisés pour le recrutement.
- Un compte Airtable (l'offre gratuite suffit pour démarrer). L'assistant crée la base si elle n'existe pas.

## Où sont vos données

Les données des familles restent dans votre Gmail, votre Drive et votre Airtable. La configuration est stockée
dans une table « Paramètres » de votre base Airtable, partagée par l'équipe. Ce dépôt ne contient aucune donnée
de famille et n'en reçoit jamais.

## Pour contribuer

Voir `CLAUDE.md` (même contenu dans `AGENTS.md`) et `docs/CONVENTIONS-MODELE.md`. Tests :
`python -m pytest tests`. Après toute modification du dossier `recrutement-creche/`, reconstruire les fichiers
à télécharger : `python outils/construire.py`.

Licence MIT.
