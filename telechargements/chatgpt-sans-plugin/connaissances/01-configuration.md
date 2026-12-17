# Skill : configuration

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


---

# Référence : configuration/references/modeles-mails.md

# Modèles de mails à créer pendant la configuration

Ces six modèles sont ajoutés dans la table `{{airtable.table_templates}}` (Templates Mails) de la nouvelle
crèche : un enregistrement par modèle, avec les champs `Nom du template`, `Étape liée`, `Objet` et `Corps`.
Copier le texte du bloc `text` tel quel dans `Corps`. Les noms ci-dessous sont les noms standard utilisés à la création : le plugin retrouve chaque modèle par la clé `modeles.*` des paramètres, qui peut porter un autre nom si la crèche avait déjà ses modèles.

Notes pour l'assistant :

- Les corps sont écrits au **vouvoiement**. Si `{{style.adresse_familles}}` vaut `tutoiement`, transposer au
  tutoiement en créant les modèles (vous, votre, vos deviennent tu, ton, tes), sans changer la structure.
- Les `{{clé}}` sont des paramètres de la crèche : les laisser tels quels dans les modèles. Le plugin les
  remplace par la valeur de la table Paramètres au moment de préparer chaque brouillon, ce qui garde les
  modèles à jour quand un paramètre change. Les `{Parent 1}`, `{Enfant}` et autres accolades simples sont des
  données de la fiche famille : ne jamais les remplacer dans le modèle.
- Le premier contact part avec deux pièces jointes : le dépliant (`{{drive.depliant}}`) et le projet
  pédagogique (`{{drive.projet_pedagogique}}`), téléchargés depuis Drive.
- Aucun modèle ne contient de date ni de créneau inventé. Une date inconnue reste une variable.

---

## Mail RDV 1 (premier contact)

Étape liée : Prospect

Objet : {{creche.nom}} : informations et processus de recrutement

```text
Bonjour {Parent 1}, bonjour {Parent 2},

Merci pour votre message. Je m'appelle {{responsable.prenom}} et je suis {{responsable.fonction}} à
{{creche.nom}} ({{creche.type}}, {{creche.ville}}). Nous accueillons les enfants à partir de
{{creche.age_minimum}}. Vous trouverez en pièce jointe notre dépliant de présentation et notre projet
pédagogique, qui vous donnent un premier aperçu de la crèche.

Le recrutement se déroule en trois étapes :
- Étape 1 : une visio d'information d'environ 1h30, souvent avec d'autres familles, à {{rdv.horaire_visio}}.
  La présence des deux parents est nécessaire.
- Étape 2 : une observation à la crèche avec {Enfant}, de {{rdv.horaire_observation}}, à l'adresse suivante :
  {{creche.adresse}}.
- Étape 3 : une visio d'environ 1h30, à {{rdv.horaire_visio}}, avec les deux parents et un professionnel de
  la crèche. C'est à ce moment que nous décidons ensemble de la suite.

Je n'ai pas encore de date de visio à vous proposer. Je vous préviens dès qu'une session est fixée.

Pour compléter votre fiche, pourriez-vous me préciser par retour de mail : la date de naissance (ou la date
prévue) et le prénom de votre enfant, vos professions respectives, votre adresse postale et votre mode de
garde actuel ?

Bien à vous,

{{responsable.signature}}
```

---

## Confirmation RDV 1

Étape liée : RDV 1

Objet : RDV 1 : visio d'information le {Date RDV}

```text
Bonjour {Parent 1}, bonjour {Parent 2},

C'est noté : on se retrouve le {Date RDV}, à {Heure RDV}, pour une visio d'information d'environ 1h30 avec
d'autres familles, sur ce lien :
{{rdv.lien_visio}}

Merci d'être là tous les deux. Je vous joins le projet pédagogique de la crèche et le menu de la semaine, pour
la curiosité.

À très vite,

{{responsable.signature}}
```

Note pour l'assistant : quand une famille confirme le RDV 1 sans avoir reçu de premier contact, le plugin
réunit ce mail et le modèle « Mail RDV 1 (premier contact) » en un seul envoi (règle du skill
`recrutement-workflow`). Ne pas créer un modèle supplémentaire pour ce cas.

---

## Mail réservation RDV 2

Étape liée : RDV 2

Objet : RDV 2 - Créneau d'observation à la crèche

```text
Bonjour {Parent 1},

Comme promis, voici le lien pour choisir votre créneau pour l'heure d'observation à la crèche (RDV 2) :

{{rdv.lien_reservation_rdv2}}

C'est de {{rdv.horaire_observation}} à l'adresse suivante : {{creche.adresse}}.
Venez tous les trois avec {Enfant} !

Une fois votre créneau choisi, je valide avec les professionnels de la crèche et je vous confirme la date
définitive et les modalités. Ils seront prévenus de votre venue et vous accueilleront sur place.

À très vite,

{{responsable.signature}}
```

---

## Confirmation RDV 2

Étape liée : RDV 2

Objet : RDV 2 : observation à la crèche le {Date RDV}

```text
Bonjour {Parent 1}, bonjour {Parent 2},

C'est confirmé : on vous attend le {Date RDV}, de {{rdv.horaire_observation}}, à la crèche :
{{creche.adresse}}.

Les professionnels sont prévenus de votre venue. Venez avec {Enfant}, vous pourrez observer la vie de la
crèche et poser toutes vos questions.

Quelques consignes pratiques :
- [Consignes pratiques de la crèche : à compléter]

À très vite,

{{responsable.signature}}
```

Note pour l'assistant : ne jamais inventer les consignes pratiques (code d'entrée, chaussures, poussettes,
accès). Pendant la configuration, demander à la personne les consignes propres aux locaux, puis remplacer la
ligne entre crochets par une puce par consigne. Si elle n'en a pas, supprimer le bloc « Quelques consignes
pratiques » et sa ligne. C'est le seul mail où le skill autorise une liste à puces dans le corps, avec
celui du premier contact (étapes du process).

---

## Confirmation RDV 3

Étape liée : RDV 3

Objet : RDV 3 : visio de validation le {Date RDV}

```text
Bonjour {Parent 1}, bonjour {Parent 2},

Merci pour votre venue, le retour de l'équipe est positif et {Enfant} a l'air de s'être senti à l'aise. Si
c'est toujours bon pour vous, la dernière étape est une visio de validation.

On se retrouve le {Date RDV}, à {Heure RDV}, pour environ 1h30, sur ce lien :
{{rdv.lien_visio}}

La présence des deux parents est nécessaire. Un membre de l'équipe de la crèche sera là également. Je vous
joins le projet pédagogique pour le relire si vous le souhaitez.

À très vite,

{{responsable.signature}}
```

Note pour l'assistant : ce modèle est le cas standard (RDV 3 le lendemain ou plus tard). Pour un RDV 3 le
même jour que le RDV 2, le skill demande de ne pas l'utiliser tel quel : rédiger un brouillon libre.

---

## Mail confirmation inscription

Étape liée : Inscription

Objet : Votre inscription à {{creche.nom}}

```text
Bonjour {Parent 1}, bonjour {Parent 2},

Bonne nouvelle : la décision est collective et {Enfant} est accepté à {{creche.nom}}. Bienvenue !

Pour finaliser l'inscription, voici ce qu'il vous reste à faire. Je vous joins le dossier d'inscription, le
questionnaire, le projet pédagogique et le règlement intérieur. Merci de les remplir et de me les renvoyer, avec
les pièces demandées dans le dossier, par retour de mail.

Le dossier précise aussi les montants à prévoir : {{creche.montant_adhesion}} pour l'adhésion et
{{creche.montant_garantie_cles}} pour la garantie des clés, ainsi que la façon de les régler.

L'adaptation de {Enfant} est prévue pour le moment le {Adaptation souhaitée}. Je vous confirme la date
définitive dès que votre dossier est complet.

Bien à vous,

{{responsable.signature}}
```

Note pour l'assistant : les liens des documents (dossier, questionnaire, projet pédagogique, règlement) sont
ceux des paramètres `drive.*` ; le questionnaire part en copie au nom de la famille. Ne jamais joindre de
coordonnées bancaires dans ce mail sans que la personne responsable l'ait demandé.


---

# Référence : configuration/references/parametres.md

# Dictionnaire des paramètres

Chaque paramètre est une ligne de la table Airtable **Paramètres** : colonne `Clé` (exactement comme
ci-dessous), colonne `Valeur`, colonne `Description` (reprendre « Ce que c'est »). Dans les skills et les
commandes, la notation `{{clé}}` désigne la valeur de cette ligne.

Colonne « Source » :
- **question** : demander à la personne ;
- **détecté** : trouver avec les connecteurs, puis faire confirmer ;
- **créé** : créer pendant la configuration (après accord), puis enregistrer l'identifiant.

Colonne « Portée » : **crèche** (stable d'une année sur l'autre) ou **responsable** (change à la passation).

Une valeur inconnue s'enregistre `A_RENSEIGNER`. Le plugin fonctionne quand même : quand une tâche a besoin
d'une valeur `A_RENSEIGNER`, il la demande et propose de l'enregistrer.

## 1. La personne responsable

| Clé | Ce que c'est | Question | Exemple | Source | Portée |
|---|---|---|---|---|---|
| `responsable.prenom` | Prénom de la personne qui gère le recrutement | Quel est ton prénom ? | Camille | question | responsable |
| `responsable.nom` | Nom de famille | Et ton nom de famille ? | Martin | question | responsable |
| `responsable.fonction` | Fonction dans la crèche | Quel est ton rôle dans la crèche ? | responsable recrutement | question | responsable |
| `responsable.email` | Compte Gmail connecté au plugin | (lire le compte du connecteur Gmail) | camille@example.org | détecté | responsable |
| `responsable.signature` | Signature des mails, sur plusieurs lignes | Quelle signature mettre en bas des mails ? (proposer : prénom, fonction, nom de la crèche, alias recrutement) | Camille / Responsable recrutement, Crèche Les Lucioles | question | responsable |
| `style.adresse_familles` | Registre avec les familles : `tutoiement` ou `vouvoiement` | Tu tutoies ou tu vouvoies les familles dans les mails ? | vouvoiement | question | crèche |

## 2. La crèche

| Clé | Ce que c'est | Question | Exemple | Source | Portée |
|---|---|---|---|---|---|
| `creche.nom` | Nom complet | Quel est le nom complet de la crèche ? | Crèche Les Lucioles | question | crèche |
| `creche.nom_court` | Nom court | Et son nom court, celui de tous les jours ? | Les Lucioles | question | crèche |
| `creche.type` | Type de structure | Quel type de structure ? (crèche parentale, associative, municipale…) | crèche parentale | question | crèche |
| `creche.ville` | Ville ou arrondissement | Dans quelle ville ou quel arrondissement ? | Paris 11e | question | crèche |
| `creche.adresse` | Adresse postale (lieu du RDV 2) | Quelle est l'adresse de la crèche ? | 1 rue Exemple, 75011 Paris | question | crèche |
| `creche.telephone` | Téléphone de la crèche | Un numéro de téléphone à donner aux familles ? | 01 00 00 00 00 | question | crèche |
| `creche.site_web` | Site web | La crèche a-t-elle un site web ? | https://lucioles.example.org | question | crèche |
| `creche.capacite` | Nombre de places | Combien de places compte la crèche ? | 20 | question | crèche |
| `creche.age_minimum` | Âge minimum à l'entrée | À partir de quel âge un enfant peut-il entrer ? | 10 mois | question | crèche |
| `creche.fuseau` | Fuseau horaire | (proposer le fuseau de la ville, faire confirmer) | Europe/Paris | détecté | crèche |
| `creche.fermeture_estivale` | Fermeture d'été | Quand la crèche ferme-t-elle l'été ? | août | question | crèche |
| `creche.montant_adhesion` | Montant du virement d'adhésion | Quel est le montant de l'adhésion ? | 50 € | question | crèche |
| `creche.montant_garantie_cles` | Montant de la garantie des clés | Y a-t-il une garantie pour les clés, de combien ? | 150 € | question | crèche |

## 3. Les adresses mail de la crèche

| Clé | Ce que c'est | Question | Exemple | Source | Portée |
|---|---|---|---|---|---|
| `emails.recrutement` | Alias d'envoi des mails de recrutement | Depuis quelle adresse partent les mails de recrutement ? (regarder les alias d'envoi du compte Gmail) | recrutement@lucioles.example.org | détecté | crèche |
| `emails.tresorerie` | Alias trésorerie | Quelle est l'adresse de la trésorerie ? | tresorerie@lucioles.example.org | question | crèche |
| `emails.vice_tresorerie` | Alias vice-trésorerie (facturation, pièces fiscales) | Et celle de la vice-trésorerie, s'il y en a une ? | vice-tresorerie@lucioles.example.org | question | crèche |
| `emails.cuisine` | Expéditeur du menu de la semaine | Qui envoie le menu de la semaine ? | cuisine@lucioles.example.org | question | crèche |
| `emails.secretariat` | Alias secrétariat | Une adresse de secrétariat ? | secretariat@lucioles.example.org | question | crèche |

## 4. L'équipe et la trésorerie

| Clé | Ce que c'est | Question | Exemple | Source | Portée |
|---|---|---|---|---|---|
| `direction.prenom` | Prénom de la direction | Comment s'appelle la personne qui dirige l'équipe (prénom) ? | Alex | question | crèche |
| `direction.fonction` | Intitulé de sa fonction | Quel est son titre ? | directeur technique | question | crèche |
| `direction.jour_absence` | Jour où la direction n'est pas là (pas d'observation ni d'adaptation ce jour-là) | Y a-t-il un jour où elle n'est jamais là ? | lundi | question | crèche |
| `tresorerie.jour_mandat` | Jour du mois où le prélèvement est lancé | Quel jour du mois la trésorerie lance-t-elle les prélèvements ? | 26 | question | crèche |
| `tresorerie.debut_facturation` | Début de la facturation d'un nouvel enfant | À partir de quand un nouvel enfant est-il facturé ? | 4e jour d'adaptation | question | crèche |
| `collectivite.nom` | Collectivité qui gère la commission d'attribution | La crèche passe-t-elle par une commission de la mairie ? Laquelle ? | Mairie du 11e arrondissement | question | crèche |
| `collectivite.email_commission` | Mail de cette commission | Quelle est son adresse mail ? | commission@example.org | question | crèche |

## 5. Les rendez-vous

| Clé | Ce que c'est | Question | Exemple | Source | Portée |
|---|---|---|---|---|---|
| `rdv.lien_visio` | Lien de visio des RDV 1 et 3 | Quel lien de visio utilisez-vous pour les rendez-vous à distance ? | https://meet.example.org/recrutement | question | crèche |
| `rdv.horaire_visio` | Horaire habituel des visios | À quelle heure ont lieu les visios ? | 21h | question | crèche |
| `rdv.horaire_observation` | Créneau de la matinée d'observation (RDV 2) | Sur quel créneau les familles viennent-elles observer ? | 10h30 à 11h30 | question | crèche |
| `rdv.lien_reservation_rdv2` | Lien de réservation en ligne du RDV 2 | Les familles réservent-elles leur créneau en ligne ? Quel lien ? | https://cal.example.org/rdv2 | question | crèche |
| `calendrier.id` | Agenda Google partagé des rendez-vous | (lister les agendas, faire choisir ou proposer d'en créer un « Recrutement ») | identifiant de l'agenda | détecté | crèche |

## 6. Les outils

| Clé | Ce que c'est | Question | Exemple | Source | Portée |
|---|---|---|---|---|---|
| `airtable.base_id` | Base Airtable du recrutement | (trouver ou créer la base) | appXXXXXXXXXXXXXX | détecté ou créé | crèche |
| `airtable.table_familles` | Table des familles (nom ou identifiant) | | Familles | détecté ou créé | crèche |
| `airtable.table_templates` | Table des modèles de mails | | Templates Mails | détecté ou créé | crèche |
| `gmail.libelle_recrutement` | Libellé des mails de recrutement | (chercher un libellé existant, sinon proposer de le créer) | Crèche/Recrutement | détecté ou créé | crèche |
| `gmail.libelle_candidats` | Sous-libellé des familles candidates | | Crèche/Recrutement/Candidats | détecté ou créé | crèche |
| `gmail.libelle_refus` | Sous-libellé refus et désistements | | Crèche/Recrutement/Refus & Abandons | détecté ou créé | crèche |
| `gmail.libelle_evenements` | Sous-libellé événements (portes ouvertes…) | | Crèche/Recrutement/Event | détecté ou créé | crèche |
| `gmail.libelle_menus` | Libellé des menus de la semaine | | Crèche/Menus | détecté ou créé | crèche |
| `drive.dossier_familles` | Dossier Drive des dossiers familles (un sous-dossier par promo, puis par enfant) | | identifiant de dossier | détecté ou créé | crèche |
| `drive.dossier_modeles_inscription` | Dossier des modèles du dossier d'inscription (PDF à envoyer) | | identifiant de dossier | détecté ou créé | crèche |
| `drive.dossier_modeles_modifiables` | Sous-dossier des sources modifiables de ces modèles | | identifiant de dossier | détecté ou créé | crèche |
| `drive.depliant` | Dépliant de présentation de la crèche | Avez-vous un dépliant de présentation ? Où est-il ? | identifiant de fichier | détecté | crèche |
| `drive.projet_pedagogique` | Projet pédagogique | Où est le projet pédagogique ? | identifiant de fichier | détecté | crèche |
| `drive.suivi_dossiers` | Google Sheet de suivi des pièces des dossiers | | identifiant de fichier | détecté ou créé | crèche |
| `drive.fiche_contacts` | Fiche contacts de l'année (annuaire des familles) | | identifiant de fichier | détecté | crèche |
| `drive.questionnaire_modele` | Questionnaire famille modèle (enquête CAF) à copier pour chaque famille | | identifiant de fichier | détecté | crèche |

## 7. Les modèles de mails

Chaque valeur est le `Nom du template` exact du modèle dans la table `{{airtable.table_templates}}`. Les noms standard ci-dessous valent pour une base créée par le plugin ; une crèche qui avait déjà ses modèles garde les siens (voir `SKILL.md`, section B, étape 2).

| Clé | Ce que c'est | Question | Exemple | Source | Portée |
|---|---|---|---|---|---|
| `modeles.premier_contact` | Modèle du premier contact (réponse à une nouvelle demande) | (rapprocher des modèles existants, voir configuration) | Mail RDV 1 (premier contact) | détecté ou créé | crèche |
| `modeles.confirmation_rdv1` | Modèle de confirmation du RDV 1 | (rapprocher des modèles existants, voir configuration) | Confirmation RDV 1 | détecté ou créé | crèche |
| `modeles.reservation_rdv2` | Modèle du mail de réservation du RDV 2 | (rapprocher des modèles existants, voir configuration) | Mail réservation RDV 2 | détecté ou créé | crèche |
| `modeles.confirmation_rdv2` | Modèle de confirmation du RDV 2 | (rapprocher des modèles existants, voir configuration) | Confirmation RDV 2 | détecté ou créé | crèche |
| `modeles.confirmation_rdv3` | Modèle de confirmation du RDV 3 | (rapprocher des modèles existants, voir configuration) | Confirmation RDV 3 | détecté ou créé | crèche |
| `modeles.confirmation_inscription` | Modèle du mail de confirmation d'inscription | (rapprocher des modèles existants, voir configuration) | Mail confirmation inscription | détecté ou créé | crèche |
