# GSheet de suivi dossier : lecture, mise à jour des statuts et vérification des pièces

Le Google Sheet de suivi des dossiers (`{{drive.suivi_dossiers}}`) liste, par famille, les pièces attendues et leur statut. Quand un mail (souvent un transfert interne de la trésorerie ou du secrétariat « pour info ») apporte des pièces du dossier d'une famille, mettre à jour ce suivi, pas seulement la fiche Airtable.

## Lire la feuille

- Structure type d'un suivi de dossier : colonne A = catégorie, B = document, C = statut (reçu, en attente, manquant), D = notes. La ligne 1 est l'en-tête.
- **Ne jamais compter les lignes de tête.** Les catégories vides, les en-têtes et les lignes vides décalent les numéros : ce qui semble être « la ligne 15 » peut être la ligne 17. Commencer par lire toute la feuille en listant chaque ligne avec son numéro réel (au moins les colonnes A à D), puis repérer la ligne visée dans cette liste.
- Si une cellule a du contenu dans une colonne de décalage, le reste de la ligne est poussé : lire les quatre premières colonnes pour voir ce qui est vraiment où.

## Mettre à jour les statuts

1. Écrire uniquement les cellules concernées (par exemple la colonne C du statut et la colonne D de la note de la ligne visée), jamais la ligne entière sauf si on veut vraiment la réécrire. Une écriture remplace le contenu des cellules ciblées.
2. Regrouper une plage contiguë en une seule écriture (par exemple quatre documents qui passent à « reçu » d'un coup) plutôt qu'une écriture par cellule.
3. Mettre dans la note ce qui permet de s'y retrouver : date de réception et format (« Reçu le JJ/MM (PDF) »).
4. **Relire la plage après écriture** et confirmer que la bonne ligne a changé. Si une écriture a touché la mauvaise cellule, la corriger explicitement, sans réécrire toute la colonne.
5. Si l'écriture échoue parce que la plage n'existe pas, relire la feuille avant de réessayer.

## Piège : le suivi peut être en retard sur la réalité

- Une famille peut envoyer ses pièces à la trésorerie (ou par un autre canal) sans que le fil recrutement le sache : les lignes restent « en attente » jusqu'au transfert interne. Ne pas conclure « manquant » sur la seule base du suivi.
- Quand un transfert « pour info » arrive (trésorerie vers recrutement, présidence ou secrétariat), il n'y a aucune réponse à envoyer. Réconcilier par les **noms de fichiers** des pièces jointes (par exemple un avis d'imposition dont le nom indique l'année de revenus attendue : voir `references/checklist-dossier.md`), puis mettre à jour :
  1. le suivi : statuts en colonne C et notes en colonne D des lignes concernées ;
  2. la fiche Airtable : `Notes famille` en **concaténant** à la valeur existante (jamais d'écrasement) et `Prochaine action` datée.
- Lister ce qui reste réellement en attente après la réconciliation (par exemple carnet de vaccination, certificats médicaux avant l'adaptation) pour décider d'une relance.
