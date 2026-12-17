# Plugin « Recrutement crèche » de la Crèche Balustrade, pour Claude et ChatGPT

Ce plugin a été conçu pour la **Crèche Balustrade**, une crèche associative. C'est l'outil de la personne
bénévole qui y gère le recrutement des familles, et il se transmet d'un bénévole à l'autre.

Le plugin lui-même ne contient aucune donnée de la crèche : son nom, ses adresses et ses horaires sont demandés à la
configuration. Toute autre crèche peut donc l'installer et le configurer pour elle-même.

Il lit les mails de recrutement, tient à jour la fiche de chaque famille dans Airtable, prépare les réponses dans
Gmail, vérifie et range les dossiers d'inscription dans Google Drive, et dit où en est chaque famille (RDV 1, 2 et
3, validation, adaptation).

Vous n'avez rien de technique à faire : l'assistant installe le plugin, vous pose ses questions et configure tout
lui-même. Il prépare des brouillons et **n'envoie jamais un mail sans votre accord explicite**.

## Démarrer

Copiez cette phrase dans Claude ou dans ChatGPT :

```text
Installe le plugin https://github.com/yannick-bottino/plugin-recrutement-creche et lance la configuration.
```

Dans Claude Code et Codex, l'assistant installe le plugin lui-même. Dans l'application Claude et dans ChatGPT, il
ne peut pas cliquer à votre place : il vous indique les boutons, un par un. Vous préférez suivre les étapes
vous-même ? Voir [Installation pas à pas](#installation-pas-à-pas).

## Sommaire

- [Comment ça marche](#comment-ça-marche)
- [Installation pas à pas](#installation-pas-à-pas)
- [Paramétrage](#paramétrage)
- [Mettre à jour](#mettre-à-jour)
- [Le parcours d'une famille](#le-parcours-dune-famille)
- [Au quotidien](#au-quotidien)
- [Garde-fous](#garde-fous)
- [Passer le relais](#passer-le-relais)
- [Vos données](#vos-données)
- [Ce dont vous avez besoin](#ce-dont-vous-avez-besoin)
- [Questions fréquentes](#questions-fréquentes)
- [Limites connues](#limites-connues)
- [Structure du dépôt](#structure-du-dépôt)
- [Contribuer](#contribuer)
- [Licence](#licence)

## Comment ça marche

Vous parlez à votre assistant (Claude ou ChatGPT). Le plugin lui donne les règles du recrutement. L'assistant
utilise ensuite vos propres comptes Gmail, Google Drive, Google Agenda et Airtable, grâce aux connecteurs
officiels de Claude et de ChatGPT.

![Schéma d'architecture : la personne dialogue avec l'assistant, le plugin lui donne ses instructions, et l'assistant travaille avec Gmail, Google Drive, Google Agenda et les tables Paramètres et Familles d'Airtable.](docs/visuels/01-architecture.excalidraw.svg)

Ce dépôt ne fait que fournir les instructions. **Aucune donnée de famille ne passe par lui** : tout reste dans
vos comptes.

## Installation pas à pas

Choisissez votre application. Les phrases à copier sont dans les cadres gris : le bouton en haut à droite de
chaque cadre les copie.

![Schéma d'installation : on copie la phrase dans l'assistant, qui lit INSTALLER.md puis oriente selon l'application (Claude Code, Codex, application Claude ou Cowork, ChatGPT avec ou sans plugins) jusqu'à la configuration et au plugin prêt.](docs/visuels/02-installation.excalidraw.svg)

| Application | Méthode | Mises à jour |
|---|---|---|
| **Application Claude** (claude.ai, Claude desktop, Cowork) | Vous ajoutez le catalogue du dépôt dans les plugins. | Automatiques si la synchronisation est activée. |
| **Claude Code** | Claude installe le plugin après votre accord. | Une commande, voir [Mettre à jour](#mettre-à-jour). |
| **Codex** | Codex ajoute le catalogue, vous cliquez sur Installer. | Depuis le catalogue. |
| **ChatGPT** (avec les plugins) | Vous importez un fichier `.zip`. | Nouvel import à chaque version. |
| **ChatGPT sans plugins** | Vous créez un projet et y déposez des fichiers. | Nouveau dépôt des fichiers à chaque version. |

<details open>
<summary><strong>Application Claude : claude.ai, Claude desktop, Cowork</strong></summary>

Les plugins sont disponibles sur toutes les offres. Les menus de Claude sont nommés ici comme dans l'aide
officielle d'Anthropic. Ils peuvent apparaître traduits ou légèrement différents chez vous.

1. Dans la barre latérale, ouvrez **Customize**, puis l'onglet **Plugins** (ou allez directement sur
   claude.ai/customize/plugins).
2. Cliquez sur **Add**, puis **Add marketplace**, puis **Add from a repository**.
3. Collez l'adresse du dépôt et validez :

   ```text
   yannick-bottino/plugin-recrutement-creche
   ```

4. Si l'option **Sync automatically** est proposée, activez-la : chaque nouvelle version arrivera toute seule.
5. Dans le catalogue ajouté, installez le plugin **recrutement-creche**.
6. Branchez les connecteurs Gmail, Google Drive, Google Agenda et Airtable dans les paramètres de Claude
   (rubrique Connecteurs), avec le compte du recrutement. Détails : `recrutement-creche/GUIDE-CONNECTEURS.md`.
7. Ouvrez une **nouvelle conversation** et écrivez :

   ```text
   Lance la configuration du recrutement.
   ```

Bloqué à une étape ? Écrivez dans Claude : « Je n'arrive pas à installer le plugin recrutement-creche, guide-moi
écran par écran. »

Pour un administrateur d'une offre Team ou Enterprise : la synchronisation d'un catalogue pour toute
l'organisation depuis github.com demande, d'après l'aide d'Anthropic, un dépôt privé ou interne. Copiez ce
dépôt dans un dépôt privé de votre organisation, puis synchronisez-le depuis les réglages de l'organisation.
</details>

<details>
<summary><strong>Claude Code</strong> (terminal, ou onglet Code de l'application)</summary>

1. Collez la phrase de démarrage :

   ```text
   Installe le plugin https://github.com/yannick-bottino/plugin-recrutement-creche et lance la configuration.
   ```

   Claude propose la commande d'installation et la lance après votre accord. Vous pouvez aussi la taper
   vous-même :

   ```bash
   claude plugin install recrutement-creche --marketplace yannick-bottino/plugin-recrutement-creche
   ```

2. Ouvrez une nouvelle conversation, puis écrivez « Lance la configuration du recrutement. ».
</details>

<details>
<summary><strong>Codex</strong> (application ou terminal)</summary>

1. Collez la phrase de démarrage. Codex propose d'ajouter le catalogue et le fait après votre accord. Commande
   équivalente :

   ```bash
   codex plugin marketplace add yannick-bottino/plugin-recrutement-creche
   ```

2. Ouvrez l'écran des plugins de Codex, choisissez « Recrutement crèche » et cliquez sur Installer.
3. Autorisez les connecteurs proposés (Gmail, Google Drive, Google Agenda, Airtable).
4. Écrivez « Lance la configuration du recrutement. ».
</details>

<details>
<summary><strong>ChatGPT avec les plugins</strong></summary>

1. Téléchargez le fichier
   [recrutement-creche.zip](https://github.com/yannick-bottino/plugin-recrutement-creche/raw/main/telechargements/recrutement-creche.zip).
2. Dans ChatGPT, ouvrez la page **Plugins** et importez ce fichier. Dans un espace d'entreprise, un
   administrateur peut devoir l'autoriser.
3. Autorisez les connecteurs proposés (Gmail, Google Drive, Google Agenda, Airtable).
4. Écrivez « Lance la configuration du recrutement. ».

Cet import n'a pas encore été vérifié de bout en bout, voir [Limites connues](#limites-connues). Si l'import
n'est pas proposé, passez au parcours suivant.
</details>

<details>
<summary><strong>ChatGPT sans plugins</strong></summary>

1. Téléchargez le dossier `telechargements/chatgpt-sans-plugin/` de ce dépôt (bouton **Code**, puis
   **Download ZIP**, puis ouvrez le dossier).
2. Dans ChatGPT, créez un projet nommé « Recrutement ».
3. Collez le contenu de `instructions.md` dans les instructions du projet.
4. Déposez tous les fichiers du dossier `connaissances/` dans les fichiers du projet.
5. Activez les connecteurs Gmail, Google Drive, Google Agenda et Airtable.
6. Dans le projet, écrivez « Lance la configuration du recrutement. ».

Cette version n'applique aucun garde-fou automatique : relisez chaque brouillon avant de l'envoyer.
</details>

## Paramétrage

Une fois le plugin installé, écrivez dans une nouvelle conversation :

```text
Lance la configuration du recrutement.
```

**À préparer avant de commencer** (ce qui manque pourra être donné plus tard) :

- votre prénom, votre nom et votre fonction à la crèche ;
- le nom, l'adresse et le téléphone de la crèche, son nombre de places, sa période de fermeture d'été ;
- l'adresse mail de recrutement (l'alias depuis lequel partent les mails) et celles de la trésorerie, de la
  vice-trésorerie, de la cuisine et du secrétariat ;
- le prénom de la direction et son jour d'absence ;
- le lien de visio des RDV 1 et 3, leurs horaires, le créneau d'observation du RDV 2 et le lien de réservation ;
- les consignes pratiques données aux familles pour le RDV 2 (adresse, code, ce qu'il faut apporter).

**Phrases utiles pendant la configuration :**

| Vous écrivez | Effet |
|---|---|
| « Je ne sais pas » | La valeur est notée à renseigner, la configuration continue. |
| « Reprends la configuration » | Après une interruption : l'assistant relit ce qui est enregistré et ne repose que les questions restantes. |
| « Qu'est-ce qui reste à renseigner ? » | Liste des paramètres encore vides. |
| « Change le lien de visio » | Modifie un seul paramètre, après confirmation. |
| « Je reprends le recrutement » | Passation : seules vos informations personnelles sont demandées. |

Au premier lancement, l'assistant configure tout en conversation. Vous pouvez répondre « je ne sais pas » à
n'importe quelle question : la valeur sera demandée plus tard, au moment où elle servira.

![Frise du paramétrage en cinq étapes entre la personne, l'assistant, Airtable et Gmail, Drive, Agenda, avec la création de la base si elle est absente et une boucle de questions par blocs.](docs/visuels/03-parametrage.excalidraw.svg)

L'assistant demande votre accord avant de créer quoi que ce soit, et ne supprime ni ne renomme jamais rien
d'existant. Si une base de recrutement existe déjà, il la reconnaît et propose seulement d'ajouter ce qui manque.

### Les questions posées, bloc par bloc

| Bloc | Ce que l'assistant vous demande |
|---|---|
| La personne responsable | Prénom, nom, fonction, signature des mails (il en propose une), tutoiement ou vouvoiement avec les familles. Le compte Gmail connecté est détecté. |
| La crèche | Nom, type de structure, ville, adresse, téléphone, site web, nombre de places, âge minimum, fermeture d'été, montants d'adhésion et de garantie des clés. |
| Les adresses mail | Alias d'envoi du recrutement (détecté parmi vos alias Gmail), trésorerie, vice-trésorerie, cuisine, secrétariat. |
| L'équipe et la trésorerie | Direction (prénom, fonction, jour d'absence), jour de prélèvement, début de facturation, commission d'attribution de la collectivité. |
| Les rendez-vous | Lien de visio, horaire des visios, créneau d'observation, lien de réservation du RDV 2, agenda partagé. |
| Les outils | Base et tables Airtable, libellés Gmail, dossiers et documents Drive (dépliant, projet pédagogique, questionnaire, suivi des dossiers). Presque tout est trouvé ou créé par l'assistant, avec votre accord. |

L'assistant ajoute aussi dans Airtable six modèles de mails (premier contact, confirmations des RDV 1, 2 et 3,
réservation du RDV 2, confirmation d'inscription), après vous les avoir montrés.

## Mettre à jour

| Application | Comment recevoir la nouvelle version |
|---|---|
| Application Claude | Automatique si **Sync automatically** est activé sur le catalogue. Sinon, bouton **Check for updates** sur le catalogue. |
| Claude Code | `claude plugin marketplace update recrutement-creche`, puis nouvelle conversation. |
| Codex | Depuis l'écran des plugins de Codex. |
| ChatGPT avec plugins | Importer de nouveau le dernier `recrutement-creche.zip`. |
| ChatGPT sans plugins | Remplacer les fichiers du projet par ceux du dernier `telechargements/chatgpt-sans-plugin/`. |

Vos paramètres ne bougent pas lors d'une mise à jour : ils sont dans votre table Airtable « Paramètres », pas
dans le plugin.

## Le parcours d'une famille

Chaque famille avance dans un parcours à trois rendez-vous avant la validation. L'assistant tient la fiche à jour
à chaque étape.

![Parcours d'une famille : de Prospect à Alumni en passant par trois rendez-vous, avec les sorties Non retenu, Désisté et Suspendu.](docs/visuels/04-parcours-famille.excalidraw.svg)

| Étape | Ce qui se passe | Ce que prépare l'assistant |
|---|---|---|
| Premier contact | La famille écrit ou téléphone. | Une fiche Prospect et le mail de premier contact (process en 3 étapes, demande des informations manquantes). |
| RDV 1 | Visio d'information, avec les deux parents. | Le mail de confirmation (date, lien de visio). |
| RDV 2 | Observation à la crèche, avec l'enfant. | Le mail avec le lien de réservation du créneau, puis la confirmation avec adresse et consignes pratiques. |
| RDV 3 | Visio de décision, avec un professionnel de la crèche. | Le mail d'annonce, puis, après la décision, le mail de validation ou de non-retenue. |
| Dossier d'inscription | La famille renvoie ses pièces par mail. | Le rangement dans Drive, la vérification pièce par pièce, les relances. |
| Adaptation | Deux semaines calendaires, soit 10 jours ouvrés. | La date dans la fiche, le suivi des effectifs, la mise à jour de la vice-trésorerie. |

Quand la famille renonce, l'assistant prépare un mot de compréhension, sans chercher à la retenir, et classe la
fiche en « Désisté ». Un silence n'est pas un abandon tant que la fenêtre d'accueil est ouverte.

## Au quotidien

Vous parlez normalement. Voici le déroulé quand un mail arrive.

![Frise du traitement d'un mail en treize étapes, avec la boucle « Vous corrigez » : rien n'est envoyé tant que vous n'avez pas validé le brouillon.](docs/visuels/05-traitement-mail.excalidraw.svg)

Si la plateforme ne permet pas l'envoi, l'assistant vous dit où retrouver le brouillon et vous l'envoyez depuis
Gmail. Les mails sont toujours envoyés depuis l'alias de recrutement de la crèche, jamais depuis votre adresse
personnelle.

### Ce que vous dites, ce que fait l'assistant

| Ce que vous dites | Ce que fait l'assistant |
|---|---|
| « Traite les nouveaux mails de recrutement » (commande `/recrutement-creche:triage-mails`) | Classe tous les mails non lus dans un tableau (type, famille, action conseillée). Vous choisissez lesquels traiter : « traite 1 et 2 », « traite tous sauf 3 ». Chaque brouillon est présenté un par un. |
| « Réponds à ce mail » (commande `/recrutement-creche:traiter-mail`, avec le texte collé si besoin) | Traite un seul mail : fiche, modèle, brouillon dans le fil, puis attend votre « envoie ». |
| « Où en est la promo en cours ? » (commande `/recrutement-creche:statut-recrutement`) | Compte les familles par état, les places occupées, les prochains rendez-vous, les prospects sans réponse depuis plus de 7 jours, et produit le tableau de bord. |
| « Cherche la fiche d'Inès » (commande `/recrutement-creche:chercher-candidat`) | Retrouve une fiche par adresse mail, prénom de l'enfant ou téléphone, et signale une fratrie possible. Lecture seule. |
| « Vérifie le dossier de Léo » | Passe en revue les pièces du dossier d'inscription, y compris les scans, et rédige un rapport de conformité. |
| « Range les pièces jointes de cette famille » | Crée les dossiers de promo et de l'enfant dans Drive, y dépose les pièces et enregistre le lien dans la fiche. |
| « Prépare le mail pour le RDV 2 d'Adam » | Rédige le mail avec le lien de réservation, en brouillon dans le fil, après contrôle de la fiche. |
| « Change ma signature » (commande `/recrutement-creche:configurer`) | Montre la valeur actuelle, écrit la nouvelle après votre confirmation et relit la ligne. |
| « Je reprends le recrutement » | Lance la passation, voir plus bas. |

### Le tableau de bord

La commande « où en est la promo en cours ? » peut produire une page web, `dashboard/index.html`, à ouvrir dans un
navigateur. Elle affiche :

- le remplissage actuel, les places disponibles, les départs, le pipeline actif et sa couverture ;
- le remplissage de la crèche et le funnel du pipeline ;
- le prévisionnel de rentrée et la projection des effectifs dans le temps ;
- la répartition des familles par source ;
- la liste des fiches candidates.

Si l'assistant ne peut pas écrire de fichier (certains environnements), il donne le tableau de synthèse dans la
conversation.

## Garde-fous

Ces règles sont inscrites dans les instructions du plugin et s'appliquent à toute tâche.

| Règle | En pratique |
|---|---|
| Brouillon d'abord | Rien n'est envoyé sans votre « envoie ». Aucun mode ne suspend cette règle, et le plugin ne programme aucun envoi. Dans Claude Code, un hook du plugin ajoute une fenêtre de confirmation avant tout envoi de mail : même si l'assistant se trompait, rien ne part sans votre clic. |
| Création et modification sur accord | Base, table, libellé, dossier, agenda : rien n'est créé sans votre accord. Rien d'existant n'est supprimé ni renommé. |
| Bon expéditeur | Les mails aux familles partent de l'alias de recrutement. Après création du brouillon, l'assistant vérifie l'expéditeur et les destinataires. |
| Urgence d'abord | Un signal d'urgence (santé ou sécurité d'un enfant, plainte, échéance d'une administration) arrête le déroulé normal : résumé court et vous décidez. Aucune action automatique. |
| Croiser avant d'agir | Fiche Airtable, fil Gmail entier, envois déjà partis et agendas sont lus avant toute réponse. |
| Calendrier | Pas de rendez-vous le jour d'absence de la direction ni pendant la fermeture d'été. Aucun créneau inventé. |
| Invitations d'agenda | Ajouter un invité envoie une invitation : l'assistant le fait seulement après votre validation. |
| Argent | Aucun virement n'est encouragé ni aucune coordonnée bancaire envoyée avant la validation officielle au RDV 3. |
| Données sensibles | Revenus, santé, pièces d'identité ne sont jamais recopiés dans un mail ou un commentaire. L'assistant dit seulement qu'une pièce est reçue ou manquante. |
| Pas de secrets | Aucun mot de passe, jeton ou clé d'API n'est écrit dans la table Paramètres ni dans la conversation. Aucune donnée de famille dans cette table. |
| Ne rien inventer | Une valeur inconnue reste signalée comme à compléter. L'assistant ne devine pas. |
| Relecture du brouillon | Une liste de contrôle est passée avant chaque présentation : signature, registre, accents, texte court, pas de formule commerciale. |

## Passer le relais

Quand quelqu'un d'autre reprend le recrutement, il installe le plugin avec la même phrase, puis dit « je reprends
le recrutement ». La configuration de la crèche est conservée.

![Passation en six étapes : la nouvelle personne reprend le recrutement, l'assistant charge les paramètres, pose le bloc responsable puis propose de revoir ce qui change souvent.](docs/visuels/06-passation.excalidraw.svg)

## Vos données

Les données des familles restent dans votre Gmail, votre Drive et votre Airtable. La configuration est stockée
dans une table « Paramètres » de votre base Airtable, partagée par l'équipe. Ce dépôt ne contient aucune donnée de
famille et n'en reçoit jamais.

## Ce dont vous avez besoin

- Un compte Claude ou ChatGPT.
- Le Gmail, le Google Drive et le Google Agenda utilisés pour le recrutement.
- Un compte Airtable (l'offre gratuite suffit pour démarrer). L'assistant crée la base si elle n'existe pas.

## Questions fréquentes

<details>
<summary>Faut-il savoir coder ?</summary>

Non. L'assistant fait l'installation et la configuration, et ne vous demande que ce qu'il ne peut pas faire
lui-même, par exemple activer un connecteur dans les paramètres de votre application.
</details>

<details>
<summary>Que se passe-t-il si je ne connais pas une information pendant la configuration ?</summary>

Répondez « je ne sais pas ». La valeur est notée « à renseigner » et le plugin fonctionne quand même. Quand une
tâche en a besoin, l'assistant vous la demande et vous propose de l'enregistrer.
</details>

<details>
<summary>Et si un paramètre manque ou n'est pas à jour plus tard ?</summary>

Même principe : l'assistant ne devine jamais. Il vous pose la question au moment voulu. Pour corriger une valeur,
dites par exemple « le lien de visio a changé » ou « change ma signature » : il montre l'ancienne valeur, écrit la
nouvelle après votre confirmation et relit la ligne.
</details>

<details>
<summary>Comment modifier un paramètre ?</summary>

Dites-le en une phrase, ou tapez `/recrutement-creche:configurer modifier` suivi du paramètre. Vous pouvez aussi
lire et corriger la table « Paramètres » directement dans Airtable.
</details>

<details>
<summary>Peut-on l'utiliser à plusieurs ?</summary>

La configuration vit dans la table « Paramètres » d'Airtable, partagée par l'équipe. Une nouvelle personne installe
le plugin et utilise la passation pour renseigner ses informations personnelles, sans refaire le reste.
</details>

<details>
<summary>L'assistant peut-il envoyer un mail tout seul ?</summary>

Non. Il crée un brouillon dans le bon fil Gmail, vous le présente, et ne l'envoie qu'après votre « envoie ».
</details>

<details>
<summary>Que veut dire « ChatGPT sans plugins » ?</summary>

Si votre offre ChatGPT n'accepte pas les plugins, vous créez un projet « Recrutement » et vous y déposez les
fichiers du dossier `telechargements/chatgpt-sans-plugin/` (instructions et fichiers de connaissance). Vous activez
les connecteurs, puis vous écrivez « lance la configuration ». Dans ce mode, aucun garde-fou automatique ne
s'applique : relisez chaque brouillon avant de l'envoyer.
</details>

<details>
<summary>Où sont mes données, et que voit ce dépôt ?</summary>

Vos données restent dans votre Gmail, votre Drive et votre Airtable. Ce dépôt ne contient que des instructions et
des modèles, jamais de donnée de famille.
</details>

## Limites connues

- L'import du plugin dans ChatGPT n'a pas été vérifié de bout en bout.
- Les droits des connecteurs ChatGPT (par exemple créer un libellé Gmail ou un dossier Drive) n'ont pas été
  vérifiés de bout en bout. Si un connecteur ne sait pas créer un élément, l'assistant vous guide pour le créer à
  la main, puis reprend.
- Les libellés des menus des applications changent souvent : l'assistant décrit où chercher sans promettre un
  intitulé exact.
- Sans Airtable, la configuration ne peut pas continuer. Sans Gmail, Drive ou Agenda, elle continue et les
  paramètres concernés restent à renseigner.
- Si la plateforme ne permet pas d'envoyer un brouillon, c'est vous qui l'envoyez depuis Gmail.
- Le hook de confirmation avant envoi fonctionne dans Claude Code. D'après l'aide d'Anthropic, les hooks ne
  s'appliquent pas dans le chat de l'application Claude ; pour Cowork, Codex et ChatGPT, ce n'est pas vérifié. Là,
  seule la règle écrite du plugin protège : le verrou le plus sûr reste un connecteur Gmail limité aux brouillons,
  si votre application propose ce réglage.

## Structure du dépôt

```
.
├── INSTALLER.md                 marche à suivre lue par l'assistant
├── recrutement-creche/          le plugin (seul dossier installé)
│   ├── .claude-plugin/          manifeste Claude
│   ├── .codex-plugin/           manifeste Codex et ChatGPT
│   ├── .app.json                connecteurs officiels déclarés
│   ├── GUIDE-CONNECTEURS.md     brancher Gmail, Drive, Agenda, Airtable
│   ├── commands/                les commandes (configurer, traiter-mail...)
│   ├── skills/                  configuration, recrutement-workflow, vérification, archivage...
│   └── dashboard/               modèle du tableau de bord
├── .claude-plugin/              catalogue Claude
├── .agents/plugins/             catalogue Codex
├── telechargements/             archives .plugin et .zip, pack ChatGPT sans plugin
├── docs/CONVENTIONS-MODELE.md   règles d'écriture
├── outils/construire.py         produit les fichiers à télécharger
└── tests/                       tests du dépôt
```

## Contribuer

Vous voulez améliorer le plugin, corriger un modèle de mail ou l'adapter à votre crèche ? Le guide
[CONTRIBUER.md](CONTRIBUER.md) explique comment le faire avec Claude ou Codex, sans connaissances techniques :
travail sur une branche, pull request, vérification automatique, puis publication. Pour une copie
indépendante, faites un fork et suivez la partie « Fork » du guide.

Détails techniques : voir `CLAUDE.md` (même contenu dans `AGENTS.md`) et `docs/CONVENTIONS-MODELE.md`. Tests :
`python -m pytest tests`. Après toute modification du dossier `recrutement-creche/`, reconstruire les fichiers
à télécharger : `python outils/construire.py`.

Publier une version : monter la version dans les deux manifestes et dans le catalogue Claude, reconstruire,
puis fusionner la pull request dans `main`. Les utilisateurs qui ont ajouté le catalogue la reçoivent par synchronisation ; ceux
de ChatGPT doivent importer de nouveau le fichier.

Les schémas sont dans `docs/visuels/`. Pour en modifier un, glissez le fichier `.excalidraw.svg` dans
excalidraw.com, modifiez-le, puis exportez-le en SVG avec l'option « Intégrer la scène ».

## Licence

MIT. Plugin créé pour la Crèche Balustrade et partagé librement avec les autres crèches.

Logos des schémas : Simple Icons (CC0) pour Claude, Gmail, Google Drive, Google Agenda, Airtable et GitHub ;
Lobe Icons (licence MIT, copyright LobeHub) pour OpenAI et Codex. Ces marques appartiennent à leurs détenteurs
respectifs. Elles servent seulement à signaler une compatibilité et n'impliquent aucun partenariat.
