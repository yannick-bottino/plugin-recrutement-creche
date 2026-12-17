---
description: Recherche une fiche candidat par email, prénom de l'enfant ou téléphone
argument-hint: <email, prénom de l'enfant ou numéro de téléphone>
---

> **Paramètres.** Avant toute action, charger les paramètres de la crèche avec le skill `configuration`
> (section A). Chaque `{{clé}}` de ce fichier désigne une valeur de la table Airtable `Paramètres`. Si le
> plugin n'est pas encore configuré, proposer de lancer la configuration.

Applique le skill recrutement-workflow (schéma Airtable et règles de recherche de famille).

Recherche dans la table des familles de la base de recrutement la fiche correspondant à : $ARGUMENTS

Lister les fiches avec une formule de filtre, selon la forme de la valeur :

- Contient `@` : `OR({Email Parent 1}='$ARGUMENTS', {Email Parent 2}='$ARGUMENTS')`
- Ressemble à un numéro de téléphone (chiffres, +, espaces) : `OR({Tél Parent 1}='...', {Tél Parent 2}='...')`
- Sinon : correspondance partielle sur le prénom de l'enfant, `SEARCH(LOWER('$ARGUMENTS'), LOWER({Enfant}))`. Si rien n'est trouvé, chercher aussi par nom de famille ou prénom de chaque parent.

**Fratrie.** Si plusieurs fiches partagent le même nom de famille, les regrouper et signaler « fratrie possible ».

**Affichage.** Désigner chaque famille au format `<prénom enfant> (parent1/parent2)`, jamais par le nom de famille seul.

- Fiche trouvée : afficher tous les champs remplis, en mettant en évidence l'état dans le pipeline, les dates des RDV 1, 2 et 3, les retours des RDV passés et la prochaine action.
- Plusieurs fiches : les lister avec prénom de l'enfant, nom de famille, état et email du parent 1.
- Aucune fiche : l'indiquer clairement avec la valeur recherchée.

Lecture seule : ne rien modifier dans Airtable.
