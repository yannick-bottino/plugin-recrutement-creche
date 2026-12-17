# Plugin « Recrutement crèche » pour Claude et ChatGPT

Un assistant pour la personne bénévole qui gère le recrutement des familles d'une crèche associative.

Il lit les mails de recrutement, tient à jour la fiche de chaque famille dans Airtable, prépare les réponses dans
Gmail, vérifie et range les dossiers d'inscription dans Google Drive, et dit où en est chaque famille (RDV 1, 2 et
3, validation, adaptation).

Vous n'avez rien de technique à faire : l'assistant installe le plugin, vous pose ses questions et configure tout
lui-même. Il prépare des brouillons et **n'envoie jamais un mail sans votre accord explicite**.

## Démarrer en une phrase

Copiez cette phrase dans Claude ou dans ChatGPT :

> **Installe le plugin https://github.com/yannick-bottino/plugin-recrutement-creche et lance la configuration.**

L'assistant lit la marche à suivre du dépôt (`INSTALLER.md`) et vous guide pas à pas.

## Sommaire

- [Comment ça marche](#comment-ça-marche)
- [Installation](#installation)
- [Paramétrage](#paramétrage)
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

```mermaid
flowchart LR
    P["La personne responsable"]
    A["Assistant<br/>Claude ou ChatGPT"]
    PL["Plugin Recrutement crèche<br/>règles, modèles, vérifications"]
    subgraph COMPTES["Vos comptes, via les connecteurs officiels"]
        G["Gmail<br/>mails et brouillons"]
        D["Google Drive<br/>dossiers des familles"]
        C["Google Agenda<br/>rendez-vous"]
        subgraph AT["Airtable, base de recrutement"]
            TP["Table Paramètres<br/>la configuration"]
            TF["Table Familles<br/>une fiche par famille"]
        end
    end
    P <-->|"conversation"| A
    PL -->|"instructions"| A
    A <--> G
    A <--> D
    A <--> C
    A <--> TP
    A <--> TF
```

Ce dépôt ne fait que fournir les instructions. **Aucune donnée de famille ne passe par lui** : tout reste dans
vos comptes.

## Installation

Le plus simple : copier la phrase du début dans votre assistant. Voici ce qui se passe ensuite.

```mermaid
flowchart TD
    S["Vous copiez la phrase dans Claude ou ChatGPT"] --> L["L'assistant lit INSTALLER.md<br/>dans ce dépôt"]
    L --> Q{"Quelle application ?"}
    Q -->|"Claude Code"| CC["Claude installe le plugin<br/>après votre accord"]
    Q -->|"Codex"| CX["Codex ajoute le catalogue,<br/>vous cliquez sur Installer"]
    Q -->|"Application Claude ou Cowork"| CW["Vous importez le fichier .plugin<br/>l'assistant vous indique où"]
    Q -->|"ChatGPT avec plugins"| GP["Vous importez le fichier .zip<br/>et autorisez les connecteurs"]
    Q -->|"ChatGPT sans plugins"| GS["Vous créez un projet<br/>et y déposez les fichiers fournis"]
    CC --> N["Nouvelle conversation"]
    CX --> N
    CW --> N
    GP --> N
    GS --> N
    N --> CF["Vous écrivez<br/>lance la configuration"]
    CF --> OK["Le plugin est prêt"]
```

| Application | Ce qui se passe |
|---|---|
| **Claude Code** (terminal ou onglet Code de l'application) | Claude installe le plugin lui-même. Vous ouvrez une nouvelle conversation et tapez « lance la configuration ». |
| **Codex** (application ou terminal) | Codex ajoute le catalogue du dépôt. Vous cliquez sur « Installer » dans l'écran des plugins, puis la configuration démarre. |
| **Claude** (application, Cowork) | Vous téléchargez `telechargements/recrutement-creche.plugin` et l'importez dans l'écran des plugins (deux clics). Claude vous indique où. |
| **ChatGPT** (avec les plugins) | Vous téléchargez `telechargements/recrutement-creche.zip` et l'importez dans la page Plugins. Dans un espace d'entreprise, un administrateur peut devoir l'autoriser. |
| **ChatGPT sans plugins** | Vous créez un projet et y déposez les fichiers de `telechargements/chatgpt-sans-plugin/`. ChatGPT vous montre comment. |

Les connecteurs (Gmail, Google Drive, Google Agenda, Airtable) s'activent dans les paramètres de votre
application. Le guide `recrutement-creche/GUIDE-CONNECTEURS.md` détaille chaque cas, et l'assistant vous
l'explique au moment voulu. Aucune clé Google à créer.

## Paramétrage

Au premier lancement, l'assistant configure tout en conversation. Vous pouvez répondre « je ne sais pas » à
n'importe quelle question : la valeur sera demandée plus tard, au moment où elle servira.

```mermaid
sequenceDiagram
    actor P as La personne
    participant A as Assistant
    participant AT as Airtable
    participant GD as Gmail, Drive, Agenda
    A->>P: Annonce le déroulé en trois lignes
    A->>GD: Étape 1, vérifie que les connecteurs répondent
    A->>AT: Étape 2, cherche la base de recrutement
    alt Aucune base trouvée
        A->>P: Propose de créer la base et ses tables
        P->>A: Donne son accord
        A->>AT: Crée Familles, Templates Mails et Paramètres
    end
    loop Étape 3, un bloc de questions à la fois
        A->>P: Pose les questions du bloc
        P->>A: Répond, même en partie
        A->>P: Reformule et demande un oui
    end
    A->>P: Étape 4, propose libellés Gmail, dossiers Drive, agenda
    P->>A: Donne son accord
    A->>GD: Crée ou réutilise ce qui est validé
    A->>AT: Étape 5, écrit une ligne par paramètre
    A->>AT: Relit la table
    A->>P: Récapitulatif, test à blanc sans rien envoyer
```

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

## Le parcours d'une famille

Chaque famille avance dans un parcours à trois rendez-vous avant la validation. L'assistant tient la fiche à jour
à chaque étape.

```mermaid
flowchart LR
    PR["Prospect<br/>premier contact"] --> R1["RDV 1<br/>visio d'information"]
    R1 --> R2["RDV 2<br/>observation à la crèche"]
    R2 --> R3["RDV 3<br/>visio de décision"]
    R3 --> V["Validé<br/>dossier d'inscription"]
    V --> AD["En adaptation"]
    AD --> I["Intégré"]
    I --> AL["Alumni"]
    R3 -->|"décision négative"| NR["Non retenu"]
    X["À tout moment avant l'intégration"] -.->|"la famille renonce"| DE["Désisté"]
    X -.->|"pause décidée"| SU["Suspendu"]
```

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

```mermaid
sequenceDiagram
    actor P as La personne
    participant A as Assistant
    participant G as Gmail
    participant AT as Airtable
    P->>A: Traite le mail de la famille d'Adam
    A->>G: Lit le fil entier
    A->>AT: Cherche et lit la fiche de la famille
    A->>A: Classe le mail, choisit le modèle, adapte le texte
    A->>G: Crée le brouillon dans le fil
    A->>P: Présente l'analyse et le texte complet
    alt Vous corrigez
        P->>A: Change cette phrase
        A->>G: Met à jour le brouillon
        A->>P: Présente à nouveau
    end
    P->>A: Envoie
    A->>G: Envoie le brouillon, pose les libellés
    A->>AT: Met à jour la fiche
    A->>P: Mail envoyé, fiche à jour
```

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
| Brouillon d'abord | Rien n'est envoyé sans votre « envoie ». Aucun mode ne suspend cette règle, et le plugin ne programme aucun envoi. |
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

```mermaid
flowchart TD
    S["La nouvelle personne dit<br/>je reprends le recrutement"] --> C["L'assistant charge les paramètres<br/>et montre qui est enregistré"]
    C --> R["Il pose seulement le bloc responsable<br/>prénom, nom, fonction, signature"]
    R --> Q["Il demande si le registre avec les familles change"]
    Q --> P["Il propose de revoir ce qui change souvent<br/>adresses mail, lien de visio, direction"]
    P --> M["Mise à jour, relecture, récapitulatif"]
```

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

Voir `CLAUDE.md` (même contenu dans `AGENTS.md`) et `docs/CONVENTIONS-MODELE.md`. Tests :
`python -m pytest tests`. Après toute modification du dossier `recrutement-creche/`, reconstruire les fichiers
à télécharger : `python outils/construire.py`.

## Licence

MIT.
