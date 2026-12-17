# Connecter Gmail, Drive, Agenda et Airtable

Le plugin s'appuie sur les **connecteurs natifs** de Claude et de ChatGPT. Aucune clé OAuth Google à créer, aucun projet Google Cloud.

Connecteurs utilisés :

- **Gmail** : lire les mails de recrutement, créer des brouillons.
- **Google Drive** : archiver les dossiers des familles.
- **Google Agenda** : rendez-vous des familles.
- **Airtable** : base de suivi du recrutement.

## a. Claude

1. Ouvrir les paramètres de Claude et chercher la rubrique **Connecteurs** (le libellé exact peut varier selon la version).
2. Ajouter Gmail, Google Drive, Google Agenda et Airtable, puis autoriser l'accès avec le compte concerné.
3. Pour Airtable, autoriser l'accès à l'espace de travail qui contient (ou contiendra) la base de recrutement :
   la configuration peut créer la base et ses tables si elle n'existe pas encore.
4. Écrire « lance la configuration » : l'assistant vérifie que chaque connecteur répond.

## b. ChatGPT et Codex

Le plugin déclare les connecteurs officiels dont il a besoin. À l'installation, ChatGPT ou Codex propose de les autoriser : accepter pour chacun (Gmail, Google Drive, Google Agenda, Airtable) avec le compte concerné. Si un connecteur n'est pas proposé, vérifier dans les paramètres de ChatGPT qu'il est activé pour votre espace de travail ; sinon, contacter l'administrateur de l'espace.

## c. Option avancée : Claude Code en local avec une clé Airtable

À réserver aux personnes à l'aise avec un terminal, si le connecteur Airtable n'est pas disponible.

1. Dans Airtable, créer un **Personal Access Token** avec les droits `data.records:read`, `data.records:write` et `schema.bases:read`, limité à la base de recrutement.
2. Le mettre dans la variable d'environnement `AIRTABLE_API_KEY` de votre session (ne jamais l'écrire dans un fichier du plugin ni le partager).
3. Les scripts du dossier `skills/recrutement-workflow/scripts/` lisent aussi `AIRTABLE_BASE_ID` (valeur de `airtable.base_id` dans la table `Paramètres`) et `AIRTABLE_TABLE_FAMILLES` (par défaut `Familles`).

## Règle de sécurité

Le plugin rédige la réponse, la présente dans la conversation et crée le brouillon dans le bon fil Gmail. Il ne l'envoie qu'après un accord explicite (« envoie ») de la personne responsable. Si la plateforme ne permet pas l'envoi, la personne envoie elle-même depuis Gmail.

Dans Claude Code, le plugin ajoute un hook : tout outil d'envoi de mail déclenche une fenêtre de confirmation, que
la personne valide elle-même. Ailleurs, la règle reste écrite. Si votre application permet de limiter le
connecteur Gmail à la lecture et aux brouillons, faites-le : aucun mail ne pourra partir sans vous.
