# État de complétude des dossiers (traitement par lot)

Workflow pour la demande récurrente : « point sur les candidatures validées », « état de complétude des dossiers ».

## Étapes

1. **Lister les familles `Validé`** dans Airtable (règles d'accès : `references/airtable-rest-api.md`). Champs à relever : `Enfant`, `Nom de famille`, `Etat`, `Dossier Drive`, `Suivi GSheet`, `Adaptation souhaitée`, `Prochaine action`. Une adaptation proche = priorité de relance.

2. **Lire la feuille de suivi de chaque famille** (lien dans `Suivi GSheet`, modèle de la feuille : `{{drive.suivi_dossiers}}`). Structure type : catégories A (dossier rempli), B (pièces supplémentaires : vaccins, casiers, attestations, certificats médicaux), C (vice-trésorerie : avis d'imposition, RIB, virements, questionnaire famille), D (à l'adaptation : photos, fonctions). Statuts ✅ / 🔴 / ⏳.

3. **Recouper avec le contenu réel du dossier Drive de la famille** (la feuille peut être obsolète ou incomplète) : lister les fichiers du dossier. Un fichier présent dans Drive mais non marqué dans la feuille = mise à jour à faire. Un manque confirmé = relance.

4. **Vérifier l'historique des pièces jointes dans Gmail** pour confirmer que rien n'a été envoyé sans être archivé : rechercher tous les mails de la famille (expéditeurs : les adresses des deux parents), puis ceux qui portent une pièce jointe, et regarder la fenêtre postérieure à la dernière relance. La liste des mails avec pièce jointe révèle immédiatement si des pièces sont passées. Avant d'affirmer qu'une famille n'a rien envoyé, le prouver ainsi, sans oublier les pièces envoyées directement à la vice-trésorerie ou à la trésorerie.

## Livrable

Un état par famille : ✅ / 🟡 / 🔴 avec le décompte par catégorie (A/B/C/D), l'adaptation souhaitée, et l'action recommandée (relance, rien, vérifier). Signaler les familles sans dossier Drive (normal pour une entrée dans plusieurs mois).
