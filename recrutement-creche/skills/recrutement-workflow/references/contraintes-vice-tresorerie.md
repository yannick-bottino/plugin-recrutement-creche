# Trésorerie et participations familiales : process et contraintes

Règles de fonctionnement avec la vice-trésorerie et la trésorerie. Chercher leurs échanges par alias (`{{emails.vice_tresorerie}}`, `{{emails.tresorerie}}`), jamais par prénom ; une recherche sur l'expéditeur `tresorerie` retrouve aussi `vice-tresorerie`.

## Deux fonctions

- **Vice-trésorerie** (`{{emails.vice_tresorerie}}`) : calcule le taux horaire de chaque enfant, lance le mandat de prélèvement, tient un Drive avec un fichier par enfant, interroge la CAF sur les cas fiscaux.
- **Trésorerie** (`{{emails.tresorerie}}`) : tient les comptes bancaires, donc voit les virements d'adhésion et de garantie.
- **Qui confirme les virements n'est pas fixé** : l'une ou l'autre peut le faire. **Dans le doute, mettre les deux alias en copie l'un de l'autre** sur tout échange portant sur les virements (adhésion `{{creche.montant_adhesion}}`, garantie `{{creche.montant_garantie_cles}}`), plutôt que de choisir un destinataire.

## Ce que le recrutement transmet, quand, par quel canal

Pour tout nouvel enfant : **les avis d'imposition des parents, leur RIB, le premier jour d'adaptation**, et **tout changement de cette date** (elle influe sur la facturation). Canal : **mail à `{{emails.vice_tresorerie}}`, dès que c'est confirmé** ; le règlement prévoit l'envoi des documents à cette adresse.

- Délai : communiquer la date d'adaptation un à deux mois à l'avance.
- La vice-trésorerie n'utilise pas Airtable et ne consulte pas le Drive du recrutement sans notification. Ne pas compter sur la consultation des outils : envoyer un mail.
- Les familles envoient souvent leurs pièces directement à la vice-trésorerie ou à la trésorerie. Ces pièces n'arrivent pas dans le Drive du recrutement.

## Calendrier

- Le mandat est lancé **le {{tresorerie.jour_mandat}} du mois** sur la plateforme de prélèvement, et la facturation commence **au point de départ fixé par le règlement : {{tresorerie.debut_facturation}}**. Une date apprise après le {{tresorerie.jour_mandat}} décale le prélèvement : la communiquer à temps.
- Entrée en janvier : le {{tresorerie.jour_mandat}} décembre tombe pendant la fermeture. Confirmer chaque année la date limite avec la vice-trésorerie et l'écrire dans le document de passation (voir `references/calendrier-creche.md`).

## Règles fiscales tranchées

- **Millésime** : le taux de l'année N se calcule sur les revenus N-2, donc l'avis d'imposition établi en N-1. La vice-trésorerie relance chaque année toutes les familles pour le nouvel avis et l'adhésion.
- **Un avis par parent ayant la charge de l'enfant**, pas un par foyer fiscal.
- **Couple non séparé, un parent vivant ailleurs, y compris à l'étranger : les ressources des deux parents comptent** (position de la CAF, relayée par la vice-trésorerie). Sans avis français : déclaration sur l'honneur des revenus N-2. Seul un couple séparé, avec un parent qui assume seul la charge, relève de la monoparentalité.
- Conséquence : demander au dossier si les parents sont séparés ou si le second parent est seulement éloigné, et le dire à la vice-trésorerie.
- Changement de situation (perte de revenus, séparation, nouvel enfant) : révision possible, appréciée par la vice-trésorerie. Le recrutement cite la clause et route la demande (`references/mails-tresorerie-et-verification-envois.md`).

## Politique des virements

La règle « pas de virement avant le RDV 3 validé » est ferme : les virements sont autorisés seulement quand `Etat` = `Validé` (RDV 3 validé). Dans ce cas on ne dissuade pas la famille. Vérifier le statut dans la fiche avant de rédiger. Dans ce cas, noter dans la feuille de suivi que la réception du virement est à confirmer.

## Récapitulatif mensuel

Un point par mois à la vice-trésorerie (trésorerie en copie) : adaptations des 60 prochains jours et pièces de trésorerie encore ouvertes. **S'il n'y a rien à signaler, le point dit simplement « RAS »** : ne pas sauter le mois sans rien écrire. Périmètre du point : `references/recap-tresorerie-promo-courante.md`. La vice-trésorerie veut un mail par enfant au fil de l'eau, pas un tableau.

## Pièges

- **Statut tenu de mémoire** : avant d'affirmer qu'une pièce manque, vérifier dans les mails. Une famille a pu l'envoyer directement à la vice-trésorerie.
- **Objet pollué** : les groupes de discussion ajoutent un préfixe à l'objet des mails. Ne pas le reprendre dans les réponses.
- **Message lisible seulement en citation** : un message ancien peut n'apparaître que cité dans la réponse suivante. Lire les citations avant de dire qu'un échange n'existe pas.
- **Attribution** : vérifier qui a écrit quoi dans un fil avant de prêter une position à la vice-trésorerie ou à un ancien responsable du recrutement.
- **Base pas à jour** : une fiche Airtable peut être en retard sur la réalité (état, dates). Corriger la fiche et le signaler dans le point suivant.
