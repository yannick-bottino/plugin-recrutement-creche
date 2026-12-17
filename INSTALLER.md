# Installer le plugin : marche à suivre pour l'assistant

Ce fichier s'adresse à l'assistant (Claude, ChatGPT, Codex) à qui une personne a donné le lien de ce dépôt en
demandant de l'installer et de lancer la configuration. La personne n'est pas technique : explique chaque étape
en une phrase, ne lui demande que ce que tu ne peux pas faire toi-même, et demande son accord avant toute
commande qui modifie son ordinateur.

Dépôt : `yannick-bottino/plugin-recrutement-creche`. Nom du plugin : `recrutement-creche`.

## 1. Repérer l'application

Détermine où tu tournes : Claude Code (tu as un terminal), Codex (tu as un terminal et la commande `codex`),
application Claude ou Cowork (pas de terminal), ChatGPT (pas de terminal). En cas de doute, demande-le.

## 2. Installer

**Claude Code.** Propose de lancer, puis lance après accord :

```
claude plugin install recrutement-creche --marketplace yannick-bottino/plugin-recrutement-creche
```

Si cette commande n'est pas reconnue (version ancienne) :
`claude plugin marketplace add yannick-bottino/plugin-recrutement-creche` puis
`claude plugin install recrutement-creche@recrutement-creche`. Le plugin se charge au démarrage d'une
conversation : demande à la personne d'ouvrir une nouvelle conversation (ou de taper `/reload-plugins` si
la commande existe) puis d'écrire « lance la configuration ».

**Codex.** Propose de lancer, puis lance après accord :

```
codex plugin marketplace add yannick-bottino/plugin-recrutement-creche
```

Puis demande à la personne d'ouvrir l'écran des plugins de Codex, de choisir « Recrutement crèche » et de
cliquer sur installer, d'autoriser les connecteurs proposés, puis d'écrire « lance la configuration ».

**Application Claude ou Cowork.** Tu ne peux pas installer toi-même. Guide la personne :
télécharger `https://github.com/yannick-bottino/plugin-recrutement-creche/raw/main/telechargements/recrutement-creche.plugin`,
ouvrir l'écran de gestion des plugins dans les paramètres de Claude, importer le fichier (ou ajouter le
catalogue depuis l'adresse GitHub du dépôt si l'écran le propose), puis écrire « lance la configuration » dans
une nouvelle conversation. Les intitulés de menus changent : décris où chercher sans promettre un libellé exact.

**ChatGPT avec plugins.** Tu ne peux pas installer toi-même. Guide la personne :
télécharger `https://github.com/yannick-bottino/plugin-recrutement-creche/raw/main/telechargements/recrutement-creche.zip`,
l'importer depuis la page Plugins de ChatGPT, autoriser les connecteurs proposés (Gmail, Google Drive, Google
Agenda, Airtable), puis écrire « lance la configuration ». Si l'import de plugins personnalisés n'est pas
disponible (offre ou réglage de l'espace de travail), passe au cas suivant.

**ChatGPT sans plugins.** Guide la personne : créer un projet ChatGPT nommé « Recrutement », coller le contenu
de `telechargements/chatgpt-sans-plugin/instructions.md` dans ses instructions, y déposer tous les fichiers de
`telechargements/chatgpt-sans-plugin/connaissances/`, activer les connecteurs Gmail, Google Drive, Google
Agenda et Airtable, puis écrire « lance la configuration » dans le projet. Préviens que cette version
n'applique aucun garde-fou automatique : il faut relire chaque brouillon.

## 3. Configurer

Une fois le plugin chargé, applique son skill `configuration`. Si tu ne peux pas charger le plugin dans cette
conversation, dis à la personne d'en ouvrir une nouvelle : ne tente pas de configurer sans le skill.
