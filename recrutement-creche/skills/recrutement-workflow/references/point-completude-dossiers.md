# Point de complétude des dossiers (familles Validé)

Quand la personne demande l'état de complétude des dossiers d'inscription des familles `Validé`, suivre cet ordre :

1. **Lister les familles `Validé`** depuis Airtable (champs : `Dossier Drive`, `Suivi GSheet`, `Adaptation souhaitée`, `Prochaine action`).
2. **Lire chaque suivi de pièces** (Google Sheet) : c'est la source principale, avec un statut par document dans quatre catégories (dossier, pièces supplémentaires, trésorerie, à l'adaptation). Voir `references/gsheet-suivi-dossier.md`.
3. **Recouper avec le contenu réel du dossier Drive** : lister les fichiers du dossier de l'enfant. Un fichier présent mais non marqué = suivi à mettre à jour. Un manque confirmé des deux côtés = relance justifiée.
4. **Lecture de l'image seulement en cas de doute** : par exemple pour vérifier qu'un gros PDF scanné ne regroupe pas plusieurs pièces (dix pages = seulement les dix premières pages du formulaire). Voir `references/verification-pieces-visuelle.md`.
5. **Famille `Validé` sans dossier Drive** (adaptation lointaine) : rien à vérifier, c'est normal, le signaler simplement. L'alerte porte sur une adaptation proche sans dossier.

## Vérifier qu'une pièce n'est pas déjà arrivée par mail

Avant de relancer une famille sur des pièces manquantes, interroger Gmail sur les messages de ses adresses parents **avec pièces jointes**, bornés par date, et lister les pièces jointes des messages trouvés. Exemple type : une famille n'a envoyé qu'un seul mail avec pièces jointes (les deux PDF du dossier) : les autres pièces n'ont jamais transité par mail, la relance est justifiée.
