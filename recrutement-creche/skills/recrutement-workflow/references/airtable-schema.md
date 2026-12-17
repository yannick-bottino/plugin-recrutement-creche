# Schéma Airtable : base de recrutement de {{creche.nom}}

Ce fichier décrit la base à créer (ou à reconnaître) pour que le plugin fonctionne. Une nouvelle crèche
recrée la base à l'identique : mêmes noms de tables, mêmes noms de champs, mêmes options. Les noms
comptent : le plugin désigne les champs par leur **nom exact**, accents et majuscules compris.

Base : `{{airtable.base_id}}`. Table des familles : `{{airtable.table_familles}}`. Table des modèles de mails :
`{{airtable.table_templates}}`.

Le plugin écrit seulement dans ces deux tables. Il n'a besoin que des droits de lecture et d'écriture sur les
enregistrements, plus la lecture du schéma (pour connaître les options des champs à choix).

## Table 1 : Familles

Une ligne = un enfant. Le champ titre est `Enfant`. Deux enfants d'une même fratrie ont deux lignes.

| Champ | Type Airtable | Options et notes |
|---|---|---|
| Enfant | Texte sur une ligne (champ titre) | Prénom de l'enfant. Enfant à naître : `À renseigner (Nom)` |
| Nom de famille | Texte sur une ligne | Si les parents ont deux noms : `Nom1 / Nom2` |
| Parent 1 | Texte sur une ligne | Nom complet, profession si connue |
| Parent 2 | Texte sur une ligne | Idem |
| Email Parent 1 | Email | Clé de recherche principale |
| Email Parent 2 | Email | |
| Tél Parent 1 | Numéro de téléphone | |
| Tél Parent 2 | Numéro de téléphone | |
| Adresse | Texte sur une ligne | Adresse postale de la famille |
| Date de naissance | Date | Format ISO `AAAA-MM-JJ` |
| Genre | Sélection unique | Fille, Garçon, Autre, Non renseigné |
| Tranche d’âge | Sélection unique | 0-1 an, 1-2 ans, 2-3 ans, 3 ans et +. Le nom contient une apostrophe typographique (’) : si vous recréez la base, gardez ce nom exact ou adaptez le skill |
| Catégorie | Sélection unique | Grand, Petit, Tout-petit |
| Année cible | Sélection multiple | Une option par promo : `AAAA-AAAA` (par exemple les 4 années autour de la promo en cours). Liste, jamais une chaîne |
| Source | Sélection unique | Bouche-à-oreille, Journée portes ouvertes, Contact direct, Parc / Voisinage, Retour famille, Alumni, plus les sources propres à la crèche (par exemple la collectivité) |
| Etat | Sélection unique | Prospect, RDV 1, RDV 2, RDV 3, Validé, En adaptation, Intégré, Alumni, Suspendu, Désisté, Non retenu |
| Date RDV 1 | Date | |
| Date RDV 2 | Date | |
| Date RDV 3 | Date | |
| Retour RDV 1 | Sélection unique | OK, En attente, Négatif |
| Retour RDV 2 | Sélection unique | OK, En attente, Négatif |
| Retour RDV 3 | Sélection unique | OK, En attente, Négatif |
| Adaptation souhaitée | Date | Premier jour d'adaptation voulu ou fixé |
| Mode de garde actuel | Texte sur une ligne | Nom de la structure ou « à domicile » |
| Prochaine action | Texte sur une ligne | Journal court : ce qui reste à faire et la trace des changements d'état |
| Motif clôture | Texte sur une ligne | Rempli pour Désisté et Non retenu |
| Notes famille | Texte multiligne | Historique et contexte, entrées datées |
| Date de sortie | Date | Départ d'un enfant intégré, ou clôture d'un dossier |
| Dossier Drive | URL | Dossier Drive de la famille |
| Suivi GSheet | URL | Feuille de suivi des pièces du dossier |
| Age (mois) | Formule | Lecture seule, voir ci-dessous |
| Age a l'adaptation (mois) | Formule | Lecture seule, voir ci-dessous |

### Formules

```
Age (mois)                 = IF({Date de naissance}, DATETIME_DIFF(TODAY(), {Date de naissance}, 'months'))
Age a l'adaptation (mois)  = IF(AND({Date de naissance}, {Adaptation souhaitée}),
                                DATETIME_DIFF({Adaptation souhaitée}, {Date de naissance}, 'months'))
```

Ces deux champs ne s'écrivent **jamais** : une écriture est refusée ou écrase la formule.

### Règles de saisie

- Les champs à choix (`Etat`, `Genre`, `Retour RDV X`, `Source`, `Catégorie`, `Tranche d’âge`) s'écrivent avec le
  **nom de l'option en clair** : `"Prospect"`. Le champ `Année cible` est une sélection multiple : `["AAAA-AAAA"]`.
- Il n'existe pas d'option `Abandonné`. Un abandon s'écrit `Etat` = `Désisté`, avec `Motif clôture` et `Date de sortie`.
- Une écriture sur un champ texte remplace tout le champ. Pour ajouter une entrée à `Notes famille` ou
  `Prochaine action` : lire la valeur actuelle, concaténer, écrire, puis relire pour vérifier.
- Les dates s'écrivent au format `AAAA-MM-JJ`.

## Table 2 : Templates Mails

Une ligne = un modèle de mail. Le plugin retrouve un modèle par son `Nom du template`.

| Champ | Type Airtable | Notes |
|---|---|---|
| Nom du template | Texte sur une ligne (champ titre) | Nom exact, voir la liste ci-dessous |
| Étape liée | Sélection unique | Prospect, RDV 1, RDV 2, RDV 3, Inscription |
| Objet | Texte sur une ligne | Objet du mail |
| Corps | Texte multiligne | Corps du mail avec ses variables |

Modèles à créer (noms standard utilisés à la création ; le plugin retrouve chaque modèle par la clé `modeles.*` des paramètres, qui peut porter un autre nom si la crèche avait déjà ses modèles) :

| Nom du template | Étape liée | Usage |
|---|---|---|
| Mail RDV 1 (premier contact) | Prospect | Présentation de la crèche, process en 3 étapes, demande d'informations |
| Confirmation RDV 1 | RDV 1 | Date, heure, lien de visio, documents joints |
| Mail réservation RDV 2 | RDV 2 | Envoi du lien de réservation du créneau d'observation |
| Confirmation RDV 2 | RDV 2 | Horaire, adresse, consignes pratiques |
| Confirmation RDV 3 | RDV 3 | Date, lien de visio, participants |
| Mail confirmation inscription | Inscription | Documents à fournir, modalités, planning |

Variables dans `Corps` : une variable s'écrit entre accolades, par exemple `{Parent 1}`, `{Enfant}`, `{Date RDV}`.
Le plugin les remplace par les données de la fiche et signale toute variable qu'il ne sait pas résoudre. Le
corps se termine par la signature `{{responsable.signature}}`.

## Vues conseillées (facultatif)

- Pipeline actif : `Etat` parmi Prospect, RDV 1, RDV 2, RDV 3, Validé, En adaptation, triée par `Prochaine action`.
- Adaptations à venir : `Adaptation souhaitée` non vide.
- Dossiers à compléter : `Etat` = Validé, `Suivi GSheet` non vide.

## Recherches (formules de filtre)

Ces formules marchent avec tout connecteur Airtable.

```
Par email          : OR({Email Parent 1}='x@example.com', {Email Parent 2}='x@example.com')
Par téléphone      : OR({Tél Parent 1}='+33600000000', {Tél Parent 2}='+33600000000')
Par prénom enfant  : SEARCH(LOWER('prenom'), LOWER({Enfant}))
Par nom de famille : SEARCH(LOWER('nom'), LOWER({Nom de famille}))
Avec date d'adaptation : NOT({Adaptation souhaitée} = '')
Pipeline actif     : OR({Etat}='Prospect', {Etat}='RDV 1', {Etat}='RDV 2', {Etat}='RDV 3')
```

Plusieurs fiches avec le même `Nom de famille` : fratrie possible, voir le skill.

## Création d'une fiche : champs minimaux

```json
{
  "Enfant": "Prénom de l'enfant",
  "Email Parent 1": "parent@example.com",
  "Etat": "Prospect",
  "Prochaine action": "RDV 1 à planifier"
}
```
