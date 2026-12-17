# Nettoyage du pipeline Airtable (avant RDV 1, abandons, dossiers dormants, reclassements)

Recette pour une demande du type « fais une passe de nettoyage du pipeline, dis-moi qui est abandonné » ou « qui peut être classé abandonné ». Le livrable est une **proposition soumise à validation**, jamais une écriture directe : la personne veut voir le pourquoi de chaque ligne avant qu'une fiche bouge. D'abord on lit et on propose, puis on applique après validation, jamais l'inverse.

## 1. Sémantique des états, à poser avant tout

La table `Familles` (`{{airtable.table_familles}}`) a 11 états et **aucune option « Abandonné »** : `Prospect`, `RDV 1`, `RDV 2`, `RDV 3`, `Suspendu`, `Validé`, `En adaptation`, `Intégré`, `Alumni`, `Désisté`, `Non retenu`. Ne pas créer d'option, ne pas en inventer une :

- **Abandon = `Désisté` + `Motif clôture`.** La nuance vit dans le motif texte, pas dans l'état.
- **`Désisté`** : la famille renonce (autre crèche, déménagement, contraintes, silence).
- **`Non retenu`** : la crèche n'a pas donné suite (temps partiel impossible, place indisponible, critères non remplis).
- **`Suspendu`** : pause explicite et datée. Ce n'est pas une poubelle : une fiche `Suspendu` dont la note dit que la famille a relancé est un dossier **vivant mal rangé**, à remettre dans le pipeline actif avec son vrai état. Une fiche `Suspendu` qui ne revient jamais fausse le pipeline actif et doit être tranchée.
- Famille vivante mais pas mûre (rentrée dans plus de 12 mois) : état inchangé et `Prochaine action` datée.

`Motif clôture` est un texte libre et `Date de sortie` une date. Un abandon s'écrit `Désisté` + `Motif clôture` + `Date de sortie`. Sans `Date de sortie` ni `Motif clôture`, le taux d'abandon est incalculable : le dire.

## 2. Trois catégories à ne pas confondre

| Catégorie | Critère | Conséquence |
|---|---|---|
| **Abandon** | Silence après au moins une relance, fenêtre d'accueil dépassée ou imminente, rien attendu de notre côté | `Désisté` + motif `Sans nouvelles` |
| **Dormant** | Année cible lointaine et process pas ouvert | Ne rien changer, éventuellement inviter à la prochaine session |
| **Dette de notre côté** | Dernier message du fil parti de chez nous avec une promesse (relance annoncée, date à venir) | Relancer, jamais classer |

Un abandon réunit **les trois critères ensemble** : (1) au moins une relance restée sans réponse ; (2) fenêtre d'accueil dépassée ou imminente ; (3) rien attendu de notre côté (le dernier message du fil est un message envoyé qui ne demande plus rien, ou dont la demande est restée sans suite). Le sens du dernier message tranche : dernier = envoyé, on attend la famille ; dernier = entrant, on attend notre réponse, donc relance à faire et non abandon.

Le piège de fond : confondre le silence avec l'abandon. Une famille qui vise une promo lointaine et n'a pas répondu à un mail d'information est **dormante**, pas perdue : la classer `Désisté` détruit une candidature viable. Le test qui tranche est l'`Année cible` avant le nombre de jours de silence. À l'inverse, une famille à qui on a promis « je vous préviens dès qu'une date est fixée » et qu'on n'a jamais rappelée est une dette de la crèche, pas un désistement.

## 3. Établir la preuve avant le verdict

- **`Prochaine action` n'est pas une source.** Le champ peut annoncer « brouillon à valider » alors que le mail est parti, ou « relance prévue » sans qu'aucune relance n'existe. **`Etat` indique l'étape attendue, pas l'étape franchie** : une fiche en RDV 2 sans `Date RDV 2` est normale (le RDV 2 se cale plusieurs mois plus tard), ce n'est pas une anomalie. À l'inverse, lire `Prochaine action` et `Notes famille` avant de croire `Etat` : une fiche `Prospect` peut avoir un RDV 1 déjà tenu. Signaler ces écarts comme cas à arbitrer, ne pas les corriger seul.
- Pour chaque fiche, interroger Gmail sur **les deux adresses parents** en expéditeur et en destinataire (les envois de la crèche peuvent ne pas porter le libellé du recrutement), et relever : date du dernier message entrant, date du dernier message envoyé, jours de silence, et qui doit agir.
- Un silence dans Gmail ne prouve pas un silence réel : téléphone, messagerie et visites à la crèche sont invisibles. Sur un abandon par silence, la confiance est **moyenne** par défaut, jamais haute, et ça s'écrit dans le rapport.
- Sur les fiches anciennes (plus de 12 mois), la boîte ne remonte souvent pas assez loin : la conclusion se rabat sur les notes Airtable, avec une confiance **basse** assumée, et un motif d'une ligne part en arbitrage au lieu d'être tranché.
- Premier geste : lire toutes les fiches en une passe (lecture paginée) et **conserver un instantané**. Il servira à prouver l'absence d'écriture parasite.

## 4. Taxonomie des motifs (6 valeurs, utilisable en statistiques)

`A trouvé une autre solution de garde` · `Contraintes d'organisation` (engagement parental, horaires, temps partiel) · `Déménagement ou éloignement` · `Calendrier incompatible` (âge minimum de `{{creche.age_minimum}}`, date d'entrée) · `Sans nouvelles` · `Autre (préciser)`.

Ne pas laisser les motifs historiques en texte libre verbeux, trop longs pour être comptés. Proposer la normalisation, la faire valider, puis écrire.

## 5. Application, après validation

1. **Écriture par lot de 10 fiches au maximum** (limite de l'API Airtable), avec `Etat`, `Motif clôture` et `Prochaine action`.
2. **L'écriture remplace le champ entier** : lire la `Prochaine action` existante (texte sur une seule ligne), puis écrire `ancien | [AAAA-MM-JJ] Etat : <avant> > <après>. Motif : <motif>. (passe de nettoyage)`. C'est la trace d'audit, elle évite d'écraser l'historique.
3. **Aucune suppression de fiche**, jamais, même un doublon manifeste : on le signale.
4. **Preuve par comparaison complète** : relire toutes les fiches et comparer champ par champ avec l'instantané pris avant. Seules les fiches ciblées doivent avoir changé. Une différence vide sur les autres est la seule preuve crédible qu'on n'a rien écrasé ; le code retour ne prouve rien.
5. Un changement d'état entraîne souvent des champs de cohérence (`Date RDV`, `Retour RDV`, `Année cible`) : les proposer dans le même mouvement, mais ne les écrire que sur validation explicite.
6. Appliquer **exactement le périmètre validé** : si la personne restreint en cours de route (« reclassements seuls »), laisser le reste intact et le dire.

## 6. Ce que la passe fait remonter presque toujours

- Des `Suspendu` qui sont en réalité des abandons ou des `Non retenu` (motif écrit, mais état jamais bougé).
- Un dossier vivant rangé en `Suspendu` (famille qui a relancé, RDV faits).
- Des `Prospect` restés ouverts alors que la famille s'est désistée par écrit : chercher le mail de désistement avant de conclure au silence.
- Un `Retour RDV N` à `OK` avec une `Date RDV N` future, ou `En attente` avec une date passée de plus de 15 jours (règle de cohérence temporelle du workflow).
- `Etat` incompatible avec les dates (RDV 2 sans RDV 1, RDV 1 avec une date RDV 2).
- Une adresse mail empruntée à une autre famille dans une fiche : priorité haute, un mail partirait chez la mauvaise personne.
- Doublons probables (même adresse parent, même nom de famille, même prénom d'enfant) : lister, ne jamais fusionner.
- Champs structurants vides sur les fiches actives : prénom de l'enfant encore « À renseigner », date de naissance, `Email Parent 1`.
- `Année cible` incohérente avec la date de naissance (entrée avant l'âge minimum de `{{creche.age_minimum}}` impossible ; grand = né en (année de rentrée − 2)).
- Un état `Désisté` ou `Non retenu` sans `Motif clôture`.

## 7. Mode de validation

- Présenter un **lot fermé** (« 6 reclassements, voici le pourquoi de chaque ligne »), pas 40 propositions à cocher une par une.
- Ce qui dépend de la mémoire de la personne se demande en concret : « la famille a arrêté de donner des nouvelles, ou c'est nous qui n'avons pas donné suite ? ». Posé en jargon d'états (`Désisté` contre `Non retenu`), il risque de ne pas être compris.
- Format de chaque proposition : fiche (nommée selon `references/nomenclature-familles.md`), état actuel, état proposé, motif proposé, confiance (basse, moyenne, haute), preuve datée, action (reclasser, compléter, relancer, laisser, arbitrer).
- Le décompte final annoncé doit être cohérent avec la liste des propositions.
- Lecture seule tant que rien n'est validé : aucune écriture Airtable, aucun mail, aucune écriture Drive pendant l'audit.
