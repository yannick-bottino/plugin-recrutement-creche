# Airtable : écrire sans casser la fiche (règles valables pour tout connecteur)

Ces règles s'appliquent quel que soit le moyen d'accès à la base `{{airtable.base_id}}` (connecteur Airtable de l'assistant, API REST, import). La table du pipeline est `{{airtable.table_familles}}`, celle des modèles de mails `{{airtable.table_templates}}`. Les champs sont toujours désignés par leur **nom**.

## Accès à la base

- Si le connecteur Airtable n'est pas disponible dans la session, le dire à la personne responsable et lui demander de le (ré)activer. Ne jamais demander ni afficher un jeton d'accès dans la conversation.
- Le jeton d'accès (Personal Access Token) doit avoir les droits de lecture et d'écriture des fiches, et la lecture du schéma de la base. Sans la lecture du schéma, les options des champs à choix se déduisent des valeurs déjà présentes dans les fiches (valeurs distinctes), jamais d'une supposition.
- Avant de requêter une table dont l'identifiant paraît douteux (erreur 403 ou 422 inattendue), relister les bases puis les tables pour retrouver l'identifiant réel. Ne jamais rejouer une requête sur un identifiant douteux.

## Chercher avant de créer (anti-doublon obligatoire)

La recherche floue d'un connecteur ne prouve pas l'absence d'une fiche. Avant toute création, lister les fiches avec une formule de filtre :

```
OR(FIND('durand',LOWER({Nom de famille})),FIND('parent@example.com',LOWER({Email Parent 1})),FIND('parent@example.com',LOWER({Email Parent 2})))
```

- Chercher par prénom de l'enfant ET noms des parents, pas seulement par adresse d'expéditeur.
- Si la réponse n'est pas vide, on ne crée rien. Sinon, créer la fiche puis la relire.
- Le champ du prénom de l'enfant s'appelle `Enfant`. Une formule qui cite un nom de champ inexistant renvoie une erreur 422 sans dire lequel : en cas de doute, lire deux fiches non filtrées pour relever les noms exacts.

## Écrire

- **Une écriture remplace tout le champ fourni** (pas d'ajout). Pour `Notes famille` et `Prochaine action` : lire la valeur actuelle, concaténer, écrire, relire. Écraser un journal fait perdre l'historique de la famille.
- `Prochaine action` est un texte sur une seule ligne : Airtable y aplatit les retours à la ligne en espace. Séparer les entrées datées par ` | `. Ce n'est pas une perte de données, rien à réparer. `Notes famille` est multiligne et conserve les retours à la ligne.
- `Motif clôture` est un texte libre, pas un champ à choix.
- Champs à choix unique : écrire le nom de l'option en clair (`"Prospect"`). Champs à choix multiple (`Année cible`) : écrire une liste (`["AAAA-AAAA"]`). Ne jamais créer une option inexistante par conversion automatique de type : si l'option manque, le signaler à la personne responsable.
- Champs calculés `Age (mois)` et `Age a l'adaptation (mois)` : ne jamais les écrire.
- Nom de champ avec apostrophe : `Tranche d’âge` contient une apostrophe typographique (’). Une apostrophe droite donne une erreur d'inconnu sur le nom du champ. Rien n'a été appliqué : corriger le nom et relancer sans risque.
- Un code de succès ne prouve rien : **relire la fiche** après chaque écriture et contrôler les champs modifiés (`Etat`, dates, fin des journaux).

## Autres connecteurs (feuille de suivi)

Pour la feuille de suivi des dossiers (`{{drive.suivi_dossiers}}`), écrire cellule par cellule en saisie brute pour que les dates ne soient pas réinterprétées, et relire la plage écrite.
