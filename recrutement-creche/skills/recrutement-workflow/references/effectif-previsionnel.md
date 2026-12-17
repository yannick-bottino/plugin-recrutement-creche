# Effectif prévisionnel d'une promo

Pattern de synthèse des effectifs par cohorte. Déclencheur : « état prévisionnel des effectifs de la promo AAAA-AAAA ».

## Étapes

1. Lire le schéma de la table `{{airtable.table_familles}}` pour connaître les options de `Année cible`.
2. Lister toutes les familles de la base avec les champs : `Enfant`, `Nom de famille`, `Etat`, `Année cible`, `Adaptation souhaitée`, `Tranche d’âge`.
3. Filtrer pour ne garder que les familles dont `Année cible` contient la promo cible.
4. Catégoriser par `Etat`.

## Catégories et code couleur

| Couleur | Catégorie | Critère |
|---------|-----------|---------|
| 🟢 | Déjà en place | Intégré + En adaptation |
| 🔵 | Entrants confirmés | Validé |
| 🟡 | En bonne voie | RDV 3 |
| 🟠 | Plus éloigné | RDV 2, RDV 1 |
| ⚪ | Prospects | Prospect |
| ❌ | Désistements | Désisté, Non retenu |

## Présentation

- Une section par catégorie avec la liste : `<prénom enfant> (parent1/parent2)` + date d'adaptation si disponible.
- Sous-section « Continuent depuis la promo précédente » pour les `Intégré` qui ont aussi l'année précédente.
- Tableau synthétique final : Catégorie | Effectif cumulé.
- Toujours inclure les désistements de la même promo (utile pour le ratio de conversion).

## Pièges

- Une famille peut avoir plusieurs promos (la précédente et la promo cible) : vérifier que la promo cible est bien présente.
- Un filtre « contient au moins une des valeurs » sur un champ à choix multiple attend une liste, pas un texte seul.
- Ne pas oublier les `Intégré` qui continuent : ce sont des enfants déjà présents.
- Vérifier les doublons de prénoms (deux enfants du même prénom) : la nomenclature `<prénom enfant> (parent1/parent2)` les distingue.
