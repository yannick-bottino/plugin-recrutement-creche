---
name: configuration
description: Configure le plugin de recrutement pour une crèche et une personne, en conversation, et charge les paramètres avant toute autre tâche. À utiliser au premier lancement, quand on demande d'installer, configurer, paramétrer ou « lancer le process de paramétrage », quand une nouvelle personne reprend le recrutement (passation), quand on veut modifier un paramètre (signature, adresse, lien de visio…), et chaque fois qu'un autre skill du plugin doit lire les paramètres de la crèche.
---

# Configuration du plugin de recrutement

Ce skill fait deux choses :

1. **Charger les paramètres** au début de chaque tâche du plugin (section A). Tous les autres skills et
   commandes en dépendent.
2. **Configurer** le plugin en guidant la personne pas à pas (sections B à F). La personne n'a rien de technique
   à faire : l'assistant pose les questions, trouve ou crée ce qui manque, et enregistre tout.

Les paramètres vivent dans une table Airtable **Paramètres**, dans la base de recrutement. Dans tous les fichiers
du plugin, la notation `{{clé}}` (par exemple `{{creche.nom}}`) désigne la valeur de la ligne `clé` de cette
table. La liste complète des clés, avec la question à poser pour chacune, est dans `references/parametres.md`.

## A. Charger les paramètres (avant toute tâche)

1. Trouver la base de recrutement avec le connecteur Airtable : lister les bases accessibles et retenir celle qui
   contient une table nommée `Paramètres` et une table `Familles`. Si une seule base correspond, la prendre sans
   demander. Si plusieurs correspondent, demander laquelle. Si aucune : il n'y a pas encore de configuration,
   proposer de la faire maintenant (section B).
2. Lire toutes les lignes de `Paramètres` (colonnes `Clé` et `Valeur`).
3. Dans la suite de la tâche, remplacer chaque `{{clé}}` des instructions par sa valeur. Ne jamais inventer une
   valeur absente. Une valeur `A_RENSEIGNER` ou absente se demande au moment où la tâche en a besoin ; proposer
   ensuite de l'enregistrer dans la table.
4. Si le connecteur Airtable n'est pas disponible : le dire, expliquer comment l'activer (section B, étape 1) et
   ne rien inventer en attendant.
5. Si une clé `modeles.*` manque (configuration antérieure à la version 1.1.0), utiliser le nom standard
   du modèle (valeur d'exemple dans `references/parametres.md`) et proposer de faire le rapprochement
   (section B, étape 2, point 4).
6. Lire la table une fois par conversation suffit, sauf si elle vient d'être modifiée.

## B. Configuration complète (première installation)

Annoncer le déroulé en trois lignes : vérification des outils, base Airtable, questions (une dizaine de minutes),
puis création des libellés et dossiers. Rappeler qu'on peut répondre « je ne sais pas » : la valeur sera
demandée plus tard.

### Étape 1 : vérifier les outils

Le plugin a besoin de quatre connecteurs : **Airtable**, **Gmail**, **Google Drive**, **Google Agenda**.
Vérifier lesquels répondent (un appel de lecture simple pour chacun). Pour chaque connecteur absent, guider la
personne selon son application, en une ou deux phrases, puis attendre qu'elle confirme :

- **Claude (application ou Cowork)** : ouvrir les paramètres de Claude, rubrique des connecteurs, activer le
  connecteur et se connecter avec le compte de la crèche.
- **Claude Code** : les connecteurs du compte claude.ai sont disponibles ; sinon taper `/mcp` pour voir l'état.
- **ChatGPT ou Codex** : le plugin déclare les connecteurs officiels ; ChatGPT propose de les autoriser. Sinon,
  dans les paramètres de ChatGPT, rubrique applications ou connecteurs, les activer à la main.

Les libellés exacts des menus changent souvent : décrire où chercher, sans promettre un intitulé. Le détail est
dans `GUIDE-CONNECTEURS.md` à la racine du plugin. Sans Airtable, on ne peut pas continuer. Sans Gmail, Drive
ou Agenda, on peut continuer et marquer les paramètres concernés `A_RENSEIGNER`.

### Étape 2 : la base Airtable

1. Chercher une base existante (section A, étape 1). Si la crèche a déjà une base de recrutement **sans** table
   `Paramètres` (cas d'une base créée avant le plugin), la reconnaître : lire son schéma et le comparer à
   `../recrutement-workflow/references/airtable-schema.md`. Signaler les écarts de noms de champs sans rien
   renommer ; proposer seulement d'ajouter ce qui manque.
2. S'il n'y a aucune base : proposer de créer la base « Recrutement <nom de la crèche> » avec les tables
   `Familles` et `Templates Mails` exactement comme dans `airtable-schema.md`. Demander l'accord une fois pour
   toute la création, puis créer. Si le connecteur ne permet pas de créer une base ou une table, guider la
   personne pour la créer dans Airtable (une base vide suffit), puis créer les champs par le connecteur ; en
   dernier recours, lui donner la liste des champs à créer à la main.
3. Créer la table `Paramètres` : champs `Clé` (texte, champ titre), `Valeur` (texte long), `Description` (texte
   long), `Portée` (sélection : crèche, responsable).
4. **Modèles de mails** (même si la base existait avant le plugin). Lire toutes les lignes de la table des
   modèles (`{{airtable.table_templates}}`). Si ses champs n'ont pas les noms `Nom du template`, `Objet`,
   `Corps`, le signaler et demander quels champs utiliser, sans rien renommer. Puis rapprocher chacun des six
   rôles d'un modèle existant : premier contact, confirmation RDV 1, réservation RDV 2, confirmation RDV 2,
   confirmation RDV 3, confirmation d'inscription. Ordre de recherche : le nom exact standard (voir
   `references/modeles-mails.md`), sinon un nom proche (mêmes mots clés, par exemple « réservation » et
   « RDV 2 », quel que soit le suffixe), sinon le champ `Étape liée`. Ne jamais deviner en silence : en cas de
   doute entre deux modèles, demander.
   - Présenter le rapprochement en tableau (rôle, modèle trouvé, objet) et le faire confirmer. Les six clés
     `modeles.*` (valeur : le `Nom du template` exact) sont enregistrées à l'étape 5.
   - Pour chaque rôle **sans** modèle : proposer d'ajouter seulement ce modèle-là depuis
     `references/modeles-mails.md` (résumé nom et objet d'abord, création après accord). Avant de créer
     « Confirmation RDV 2 », demander les consignes pratiques de la crèche (accès, code, chaussures,
     poussettes…) et remplacer la ligne `[Consignes pratiques de la crèche : à compléter]` par la réponse. Au
     tutoiement, transposer le modèle. Ne jamais modifier, renommer ni supprimer un modèle existant.
   - Base neuve : proposer les six modèles d'un coup, avec leurs noms standard, selon la même règle.

### Étape 3 : les questions

Suivre l'ordre de `references/parametres.md`, **un bloc à la fois** (responsable, crèche, adresses, équipe et
trésorerie, rendez-vous). Pour chaque bloc :

- poser toutes les questions du bloc dans un seul message, numérotées, avec l'exemple entre parenthèses ;
- pour les paramètres « détecté », proposer la valeur trouvée et demander confirmation (compte Gmail connecté,
  alias d'envoi disponibles, fuseau de la ville) ;
- accepter les réponses dans le désordre et les réponses partielles ; reformuler en une ligne ce qui a été
  compris ; relancer seulement les questions restées sans réponse ;
- ne pas passer au bloc suivant sans un « oui » sur le récapitulatif du bloc.

Pour la signature, proposer un modèle construit avec les réponses (prénom, fonction, nom de la crèche, alias
recrutement) et le faire valider tel quel.

### Étape 4 : libellés Gmail, dossiers Drive, agenda

1. **Gmail** : lister les libellés existants. Si des libellés de recrutement existent déjà, proposer de les
   réutiliser. Sinon proposer la structure : `Crèche/Recrutement`, avec les sous-libellés `Candidats`,
   `Refus & Abandons`, `Event`, et `Crèche/Menus`. Créer après accord. Si le connecteur ne sait pas créer de
   libellé, donner la marche à suivre dans Gmail et attendre la confirmation.
2. **Drive** : chercher les dossiers existants (dossiers familles, modèles du dossier d'inscription) et les
   documents (dépliant, projet pédagogique, questionnaire, fiche contacts, suivi des dossiers). Faire confirmer
   chaque trouvaille. Pour ce qui manque, proposer de créer les dossiers `Recrutement/Dossiers familles` et
   `Recrutement/Modèles dossier d'inscription` (avec `Versions modifiables`) ; les documents propres à la crèche
   ne s'inventent pas : les marquer `A_RENSEIGNER`.
3. **Agenda** : lister les agendas, faire choisir celui des rendez-vous de recrutement, ou proposer d'en créer un
   nommé « Recrutement ». Jamais l'agenda principal de la personne par défaut.

### Étape 5 : enregistrer et vérifier

1. Écrire une ligne par clé dans `Paramètres` (`Clé`, `Valeur`, `Description` reprise du dictionnaire,
   `Portée`), y compris les six clés `modeles.*` issues du rapprochement. Les valeurs inconnues valent
   `A_RENSEIGNER`.
2. Relire la table et afficher un récapitulatif court : ce qui est configuré, ce qui reste `A_RENSEIGNER`.
3. Test à blanc, sans rien envoyer : chercher les mails non lus du libellé de recrutement et compter les fiches
   par `Etat`. Montrer le résultat en deux lignes.
4. Terminer par trois exemples de demandes à faire ensuite : « traite les nouveaux mails de recrutement »,
   « où en est la promo en cours ? », « vérifie le dossier de [prénom de l'enfant] ».

## C. Passation : une nouvelle personne reprend le recrutement

Déclencheurs : « je reprends le recrutement », « je remplace X », ou une table `Paramètres` dont
`responsable.email` ne correspond pas au compte Gmail connecté.

1. Charger les paramètres (section A) et montrer qui est enregistré comme responsable.
2. Poser seulement le bloc « responsable » de `references/parametres.md` (prénom, nom, fonction, signature,
   compte détecté) et demander si le registre avec les familles change.
3. Proposer de passer en revue, en un seul message, les paramètres de portée « crèche » qui changent souvent
   (adresses mail, lien de visio, direction). Ne rien modifier sans réponse.
4. Mettre à jour les lignes, relire, récapituler.

## D. Modifier un paramètre

« Change ma signature », « le lien de visio a changé »… Charger les paramètres, montrer la valeur actuelle,
écrire la nouvelle après confirmation, relire la ligne.

« Un modèle a été renommé ou ajouté dans Airtable » se règle en refaisant le rapprochement pour le rôle
concerné (section B, étape 2, point 4) : relire la table des modèles, proposer le modèle trouvé, faire
confirmer, puis mettre à jour la clé `modeles.*` correspondante.

## E. Règles de la configuration

- Ne jamais inventer une valeur : une valeur inconnue vaut `A_RENSEIGNER`.
- Demander l'accord avant de créer quoi que ce soit (base, table, libellé, dossier, agenda). Un accord global
  par étape suffit.
- Ne jamais supprimer ni renommer un élément existant (base, champ, libellé, dossier).
- Ne jamais écrire de secret (mot de passe, jeton, clé d'API) dans la table `Paramètres` ni dans la conversation.
- Aucune donnée de famille dans la table `Paramètres`.
- Si la conversation est interrompue, reprendre là où on en était : relire la table et ne reposer que les
  questions sans réponse.
