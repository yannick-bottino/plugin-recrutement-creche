---
description: Vue synthétique du pipeline de recrutement par état, relances et dashboard
---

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
