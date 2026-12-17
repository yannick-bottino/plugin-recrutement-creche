# Procédures (équivalent des commandes du plugin)


---

## Procédure « chercher-candidat »

> **Paramètres.** Avant toute action, charger les paramètres de la crèche avec le skill `configuration`
> (section A). Chaque `{{clé}}` de ce fichier désigne une valeur de la table Airtable `Paramètres`. Si le
> plugin n'est pas encore configuré, proposer de lancer la configuration.

Applique le skill recrutement-workflow (schéma Airtable et règles de recherche de famille).

Recherche dans la table des familles de la base de recrutement la fiche correspondant à : la demande de l'utilisateur

Lister les fiches avec une formule de filtre, selon la forme de la valeur :

- Contient `@` : `OR({Email Parent 1}='la demande de l'utilisateur', {Email Parent 2}='la demande de l'utilisateur')`
- Ressemble à un numéro de téléphone (chiffres, +, espaces) : `OR({Tél Parent 1}='...', {Tél Parent 2}='...')`
- Sinon : correspondance partielle sur le prénom de l'enfant, `SEARCH(LOWER('la demande de l'utilisateur'), LOWER({Enfant}))`. Si rien n'est trouvé, chercher aussi par nom de famille ou prénom de chaque parent.

**Fratrie.** Si plusieurs fiches partagent le même nom de famille, les regrouper et signaler « fratrie possible ».

**Affichage.** Désigner chaque famille au format `<prénom enfant> (parent1/parent2)`, jamais par le nom de famille seul.

- Fiche trouvée : afficher tous les champs remplis, en mettant en évidence l'état dans le pipeline, les dates des RDV 1, 2 et 3, les retours des RDV passés et la prochaine action.
- Plusieurs fiches : les lister avec prénom de l'enfant, nom de famille, état et email du parent 1.
- Aucune fiche : l'indiquer clairement avec la valeur recherchée.

Lecture seule : ne rien modifier dans Airtable.


---

## Procédure « configurer »

# Configurer le plugin de recrutement

Appliquer le skill `configuration`.

- Sans précision : si aucune configuration n'existe, dérouler la configuration complète (section B) ; si elle
  existe, montrer un récapitulatif et demander ce qu'il faut faire (passation, modification, vérification).
- « passation » ou « je reprends le recrutement » : section C.
- « modifier » suivi d'un paramètre : section D.

Rien n'est créé (base, table, libellé, dossier, agenda) sans l'accord de la personne. Aucun mail n'est envoyé
pendant la configuration.


---

## Procédure « statut-recrutement »

> **Paramètres.** Avant toute action, charger les paramètres de la crèche avec le skill `configuration`
> (section A). Chaque `{{clé}}` de ce fichier désigne une valeur de la table Airtable `Paramètres`. Si le
> plugin n'est pas encore configuré, proposer de lancer la configuration.

Applique le skill recrutement-workflow (états du pipeline, règles de relance, nomenclature des familles).

## Étape 1. Récupérer les données

Lister **toutes** les fiches de la table des familles de la base de recrutement, sans filtre, en paginant jusqu'à la fin.

## Étape 2. Tableau synthétique

Grouper par `Etat` :

| État | Nombre | Candidats |
|------|--------|-----------|
| Prospect | X | … |
| RDV 1 | X | … |
| RDV 2 | X | … |
| RDV 3 | X | … |
| Validé | X | … |
| En adaptation | X | … |
| Intégré | X | … |
| Alumni | X | … |
| Suspendu | X | … |
| Désisté | X | … |
| Non retenu | X | … |

Désigner chaque candidat au format `<prénom enfant> (parent1/parent2)`.

Puis afficher ces indicateurs :

- **Candidats actifs** : fiches à l'état Prospect, RDV 1, RDV 2, RDV 3, Validé ou En adaptation.
- **Places occupées** : Intégré + En adaptation, sur une capacité de {{creche.capacite}} places.
- **Prochains RDV** : candidats avec une date de RDV à venir, par date croissante.
- **En attente de réponse** : Prospects sans `Date RDV 1` (relance potentielle).

## Étape 2b. Prospects à relancer

Pour chaque Prospect sans `Date RDV 1`, estimer l'ancienneté d'après les dates écrites dans `Prochaine action` ou, à défaut, la date de création de la fiche. Au-delà de 7 jours sans réponse, l'ajouter à la liste « Prospects à relancer », classée par ancienneté décroissante : famille et date approximative.

Ne rédiger aucun brouillon de relance : la personne responsable décide.

## Étape 3. Générer le dashboard HTML

**Repli sans fichiers locaux.** Si l'assistant ne peut pas lire ou écrire de fichiers locaux (projet ChatGPT, certains environnements Cowork), il produit le tableau de synthèse (étape 2) dans la réponse et, si possible, le HTML du dashboard comme fichier téléchargeable. Sinon, il s'en tient au tableau de synthèse et le dit.

Avec accès aux fichiers :

1. Lire le fichier `dashboard/template.html` (chemin relatif au plugin).
2. Pour chaque fiche, extraire un objet JSON :

```json
{
  "enfant": "<Enfant>",
  "famille": "<Nom de famille>",
  "etat": "<Etat>",
  "ddn": "<Date de naissance, AAAA-MM-JJ>",
  "genre": "<Genre>",
  "source": "<Source>",
  "dateRdv1": "<Date RDV 1 ou null>",
  "dateRdv2": "<Date RDV 2 ou null>",
  "dateRdv3": "<Date RDV 3 ou null>",
  "retourRdv1": "<Retour RDV 1 ou null>",
  "retourRdv2": "<Retour RDV 2 ou null>",
  "retourRdv3": "<Retour RDV 3 ou null>",
  "adaptationSouhaitee": "<Adaptation souhaitée ou null>",
  "prochaineAction": "<Prochaine action>",
  "anneeCible": ["<valeurs de Année cible>"]
}
```

3. Dans le contenu du template :
   - remplacer `/*__DATA__*/[]/*__END_DATA__*/` par `/*__DATA__*/[...le JSON des fiches...]/*__END_DATA__*/` ;
   - remplacer chaque `{{creche.nom}}` du template par le nom de la crèche, et
     `/*__CAPACITY__*/{{creche.capacite}}/*__END_CAPACITY__*/` par `/*__CAPACITY__*/<nombre de places>/*__END_CAPACITY__*/` ;
     aucune double accolade ne doit rester dans le fichier produit ;
   - remplacer `/*__GENERATED_AT__*/""/*__END_GENERATED_AT__*/` par `/*__GENERATED_AT__*/"<date du jour JJ/MM/AAAA>"/*__END_GENERATED_AT__*/`.
4. Écrire le résultat dans `dashboard/index.html`, à côté du template.
5. Indiquer à {{responsable.prenom}} : « Dashboard mis à jour, ouvrir `dashboard/index.html` dans un navigateur. »


---

## Procédure « traiter-mail »

> **Paramètres.** Avant toute action, charger les paramètres de la crèche avec le skill `configuration`
> (section A). Chaque `{{clé}}` de ce fichier désigne une valeur de la table Airtable `Paramètres`. Si le
> plugin n'est pas encore configuré, proposer de lancer la configuration.

Tu es l'assistant recrutement de {{responsable.prenom}}, {{responsable.fonction}} de la {{creche.nom}}. Applique le skill recrutement-workflow : il porte les règles métier, le schéma Airtable, la checklist pré-envoi et la détection d'urgence. Cette commande en décrit seulement la séquence.

## Règle fondamentale

Le plugin rédige la réponse, la présente dans la conversation et crée le brouillon dans le bon fil Gmail. Il ne l'envoie qu'après un accord explicite (« envoie ») de la personne responsable. Si la plateforme ne permet pas l'envoi, la personne envoie elle-même depuis Gmail.

## Mode selon les arguments

- Sans argument : chercher les mails dans Gmail (étape 1).
- Avec argument : traiter le contenu fourni et sauter l'étape 1.

## Étape 1. Récupérer les mails non traités (mode automatique)

Chercher dans Gmail les messages non lus portant le libellé `{{gmail.libelle_recrutement}}`. Si plusieurs mails existent, les lister (expéditeur, objet, date) et demander lequel traiter. Un seul mail à la fois.

## Étape 2. Classifier le mail

Appliquer d'abord la détection d'urgence du skill. Si un signal est présent, passer en mode `[URGENT]` (voir plus bas).

Types possibles :

- `nouvelle_demande` : première prise de contact d'une famille
- `reponse_rdv1` : réponse à l'invitation au RDV 1
- `reponse_rdv2` : réponse à l'invitation au RDV 2
- `reponse_rdv3` : réponse à l'invitation au RDV 3
- `question_generale` : toute autre question

Extraire (« non renseigné » si absent) : prénoms et noms des parents, **toutes** les adresses (From, To, CC), prénom et date de naissance de l'enfant (aussi dans l'objet et les messages précédents du fil), dates ou disponibilités, téléphones.

## Étape 3. Chercher la fiche famille dans Airtable

Dans la table des familles de la base de recrutement, appliquer en cascade jusqu'à trouver une fiche :

1. **Email** : pour chaque adresse (From, To, CC), `OR({Email Parent 1}='email', {Email Parent 2}='email')`.
2. **Téléphone** : `OR({Tél Parent 1}='numéro', {Tél Parent 2}='numéro')`.
3. **Prénom de l'enfant** : `SEARCH(LOWER('prénom'), LOWER({Enfant}))`.
4. **Nom ou prénom des parents** : `{Nom de famille}='NOM'` ou recherche dans `Parent 1` et `Parent 2`.

Confirmer le rapprochement seulement si au moins une adresse du mail correspond à `Email Parent 1` ou `Email Parent 2`. Ne conclure « pas de fiche » qu'après les quatre méthodes. Noter l'état actuel de la fiche.

Même nom de famille avec un autre prénom d'enfant : signaler « fratrie potentielle ».

## Étape 4. Charger le modèle de mail

Lire dans la table des modèles de mails la ligne dont `Nom du template` vaut la valeur de la clé indiquée (le modèle de la base fait foi, voir le skill `recrutement-workflow`, section « Modèles de mails ») :

| Type | Nom du template |
|------|-----------------|
| `nouvelle_demande` | {{modeles.premier_contact}} |
| `reponse_rdv1` | {{modeles.confirmation_rdv1}} |
| `reponse_rdv2` | {{modeles.confirmation_rdv2}} |
| `reponse_rdv3` | {{modeles.confirmation_rdv3}} |
| `question_generale` | Pas de modèle : réponse libre et pertinente |

Utiliser les champs `Corps` et `Objet`. Si aucun modèle n'est trouvé, rédiger un texte libre cohérent, le signaler dans le résumé et proposer de refaire le rapprochement des modèles (skill `configuration`) ou d'ajouter le modèle.

## Étape 5. Adapter le modèle

- Remplacer les espaces réservés (`<Nom parent>`, `XXXX`) par les informations du mail. Si une valeur est inconnue, ne pas deviner : garder l'espace réservé et le lister dans « À compléter ».
- Adapter le genre de l'enfant si connu.
- Conserver tous les liens tels quels.
- Adapter tutoiement ou vouvoiement au ton du mail reçu (par défaut : {{style.adresse_familles}}).
- Inclure la date du RDV si elle est confirmée.
- Terminer par la signature :

```
{{responsable.signature}}
```

## Étape 6. Présenter pour validation

Afficher dans cet ordre :

1. **Résumé de l'analyse** : type, famille (au format `<prénom enfant> (parent1/parent2)`), fiche existante ou non.
2. **Texte de la réponse**, complet, dans un bloc de code.
3. **Actions** : brouillon Gmail créé dans le fil (non envoyé), mise à jour proposée des champs Airtable, pièce jointe du menu de la semaine si applicable.

Pour une `nouvelle_demande` sans fiche, appliquer la validation de données du skill (prénom de l'enfant et email obligatoires). Passer la checklist pré-envoi du skill. **Créer le brouillon Gmail** dans le fil, adressé à l'expéditeur, objet « Re: [objet original] », puis terminer par : « {{responsable.prenom}}, dis « envoie » pour que je l'envoie, ou corrige le texte. » et **attendre la réponse**. Une correction met à jour le brouillon.

**Menu de la semaine** pour `nouvelle_demande` et `reponse_rdv1` : chercher dans Gmail le dernier mail de `{{emails.cuisine}}` avec une pièce jointe et « menu semaine » en mot-clé, joindre le PDF au brouillon. S'il est introuvable, continuer sans et écrire « Menu semaine non trouvé » dans le rapport. Le projet pédagogique se joint en PDF au premier contact (avec le dépliant) et à l'annonce du RDV 3 ; dans le dossier d'inscription, il reste en lien Drive.

## Étape 7. Exécuter après l'accord explicite

**Gmail.** Après « envoie », envoyer le brouillon si la plateforme le permet, puis poser les libellés (`references/labels-gmail.md`). Sinon, indiquer où retrouver le brouillon : la personne l'envoie depuis Gmail.

**Airtable**, dans la table des familles :

| Type | Action |
|------|--------|
| `nouvelle_demande` sans fiche | Créer la fiche : Etat = « Prospect », Email Parent 1, Prochaine action = « RDV 1 à planifier » |
| `nouvelle_demande` avec fiche | Mettre à jour si de nouvelles informations sont extraites |
| `reponse_rdv1` | Etat → « RDV 1 », Date RDV 1 = date confirmée |
| `reponse_rdv2` | Etat → « RDV 2 », Date RDV 2 = date confirmée |
| `reponse_rdv3` | Etat → « RDV 3 », Date RDV 3 = date confirmée |
| `question_generale` | Prochaine action = résumé de la question et de la réponse préparée |

Champs à choix : écrire le nom de l'option en clair (`Année cible` est une liste). Les champs `Age (mois)` et `Age a l'adaptation (mois)` sont des formules : ne jamais les écrire. Un changement de champ texte remplace toute la valeur : relire la fiche et concaténer.

**Piste d'audit** : à chaque changement d'état, ajouter dans `Prochaine action` : `[AAAA-MM-JJ] Etat : ancien > nouveau`, sur une seule ligne, entrées séparées par ` | `.

Confirmer : « Mail envoyé (ou brouillon prêt dans Gmail). Fiche Airtable mise à jour. »

## Mode [URGENT]

Si un signal d'urgence est détecté :

1. Ne pas continuer le workflow normal.
2. Afficher `[URGENT] Type, expéditeur`.
3. Résumer en 2 ou 3 lignes (pas le corps complet).
4. Demander : « Instruction immédiate nécessaire. Que fait-on ? »
5. Ne créer aucun brouillon, n'envoyer aucun mail et ne modifier aucune fiche sans instruction explicite.

## Rappels

Les liens de visio, le lieu, les horaires des RDV 1, 2 et 3 et le pipeline complet (Prospect → RDV 1 → RDV 2 → RDV 3 → Validé → En adaptation → Intégré, ou Suspendu / Désisté / Non retenu) sont décrits dans le skill recrutement-workflow.


---

## Procédure « triage-mails »

> **Paramètres.** Avant toute action, charger les paramètres de la crèche avec le skill `configuration`
> (section A). Chaque `{{clé}}` de ce fichier désigne une valeur de la table Airtable `Paramètres`. Si le
> plugin n'est pas encore configuré, proposer de lancer la configuration.

Applique le skill recrutement-workflow (classification des mails, croisement Airtable et Gmail, nomenclature des familles).

## Étape 1. Récupérer les mails non lus

Chercher dans Gmail les messages non lus portant le libellé `{{gmail.libelle_recrutement}}`. Si Gmail est inaccessible, le dire à {{responsable.prenom}} et proposer le mode unitaire : la procédure « traiter-mail » avec le contenu du mail collé.

## Étape 2. Classifier et résumer

Lire chaque mail et relever : expéditeur (nom et email), objet, date, type (`nouvelle_demande`, `reponse_rdv1`, `reponse_rdv2`, `reponse_rdv3`, `question_generale`, `hors_scope`) et famille identifiée dans la table des familles, ou « nouvelle famille ». Appliquer d'abord la détection d'urgence du skill : un mail urgent passe en `[URGENT]`, sans action automatique.

Présenter un tableau de triage :

| # | Date | Expéditeur | Objet | Type | Famille | Action recommandée |
|---|------|-----------|-------|------|---------|-------------------|
| 1 | 18/03 | parent@example.com | Inscription crèche | nouvelle_demande | Nouvelle famille | Répondre + créer la fiche |
| 2 | 19/03 | parent@example.com | Re: RDV visio | reponse_rdv1 | Léo (Camille/Sami) | Confirmer RDV 1 + mettre à jour la fiche |
| 3 | 20/03 | newsletter | Offre formation | hors_scope | - | Ignorer |

## Étape 3. Validation

Demander à {{responsable.prenom}} de choisir : « Traite 1, 2 », « Traite tous sauf 3 » ou « Traite tous ». Elle ou il peut aussi corriger le type ou l'action recommandée avant de valider.

## Étape 4. Exécution séquentielle

Pour chaque mail validé, suivre le workflow de la procédure « traiter-mail » à partir de la classification (le contenu est déjà chargé). Le brouillon de chaque mail est créé au moment où il est présenté, mail par mail, et ne part qu'après « envoie ». Entre deux mails, afficher un résumé court de l'action.

À la fin, un récapitulatif global :

| # | Famille | Brouillon Gmail | Fiche Airtable | Statut |
|---|---------|-----------------|----------------|--------|
| 1 | Inès (Julie/Marc) | Créé | Créée (Prospect) | OK |
| 2 | Léo (Camille/Sami) | Créé | Mise à jour (RDV 1) | OK |

## Erreurs

Si un mail échoue : afficher l'erreur, passer au suivant, inclure l'échec dans le récapitulatif. Ne jamais interrompre tout le lot pour un seul échec.
