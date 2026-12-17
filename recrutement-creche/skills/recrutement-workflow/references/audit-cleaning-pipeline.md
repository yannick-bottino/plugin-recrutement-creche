# Audit et cleaning du pipeline Airtable (stocks avant RDV 1 et abandons)

## Quand

La personne responsable demande « une passe de cleaning », « les candidats qu'on peut catégoriser en abandonnés » ou « la bonne vision du pipeline ». Elle veut des **propositions justifiées**, jamais des modifications directes : on soumet, elle valide, on applique.

## Règles de fond

- `Etat` n'a **pas** d'option « Abandonné ». Un abandon se traduit par `Désisté` + `Motif clôture`. Un refus de notre côté (temps partiel impossible, place indisponible, critères non remplis) se traduit par `Non retenu`, jamais par `Désisté`.
- `Suspendu` ne doit pas servir de fourre-tout : c'est ce qui laisse des dossiers morts dans les compteurs pendant des mois. Tout `Suspendu` doit avoir un motif daté, sinon il se reclasse.
- **Un silence n'est pas une preuve d'abandon.** Trois cas à distinguer avant toute proposition :
  - *abandon* : fenêtre d'accueil dépassée, relance restée sans réponse, et rien n'est attendu de notre côté ;
  - *dormant* : année cible future ou processus pas encore ouvert, le silence ne coûte rien ;
  - *en attente de nous* : la famille a répondu, ou nous lui avons promis quelque chose.
- Le troisième cas est celui qu'on rate le plus vite. Avant de proposer une sortie, établir **qui doit agir**.

## Étape 1, mesurer avant de conclure

1. Lister toutes les fiches de la table `{{airtable.table_familles}}` et en garder une copie (valeurs brutes) : elle servira de preuve d'absence d'écriture à la fin.
2. Compter par `Etat`, puis regarder la complétude de `Date de sortie` et `Motif clôture` sur les `Désisté`. Une base où aucune fiche désistée n'a de date de sortie rend toute statistique fausse : c'est un résultat de l'audit, pas un détail.
3. Relever les `Email Parent 1/2` en doublon ou croisés entre deux familles. Un mail qui part chez la mauvaise famille est l'anomalie la plus coûteuse, elle passe avant le reste.
4. Pour le pipeline avant RDV 1 (`Prospect` et `RDV 1`), établir par famille le dernier message reçu, le dernier envoyé et le nombre de jours de silence, à partir des libellés `{{gmail.libelle_candidats}}` et `{{gmail.libelle_recrutement}}`. Lire le corps des messages utiles est le vrai travail de l'audit.

## Étape 2, cadrer l'analyse

- **Lecture seule** : aucune écriture dans Airtable, aucune suppression même sur un doublon évident, aucun mail ni brouillon, aucune écriture Drive.
- Les chiffres de l'étape 1 sont un point de départ, pas une source.
- Quatre tâches : pipeline avant RDV 1 ; `Suspendu` ; `Désisté` (date de sortie et motif normalisé, tâche mécanique et volumineuse) ; contrôles de cohérence globaux.
- Livrable : un tableau de propositions avec un schéma fixe par fiche : identifiant de la fiche, famille (nomenclature `<enfant> (parent1/parent2)`), état actuel, état proposé, motif proposé, date de sortie proposée, confiance, preuve, action.
- Taxonomie des motifs : 6 valeurs maximum, chacune correspondant à un levier différent pour la crèche (solution de garde concurrente, engagement parental, géographie, calendrier et âge minimum, sans nouvelles, autre). Vingt-cinq motifs libres ne produisent aucune statistique.

## Étape 3, vérifier avant de présenter

- **Prouver l'absence d'écriture** : relire toutes les fiches après l'analyse et comparer avec la copie de l'étape 1. Un écart nul est la seule preuve.
- Contrôler le tableau de propositions : chaque fiche existe, n'apparaît qu'une fois, chaque état proposé appartient aux options autorisées du champ.
- Refaire soi-même le contrôle des conclusions d'abandon les plus lourdes : ouvrir le message cité (désistement écrit, refus explicite) et lire le corps. Les conclusions d'absence sont la partie la moins fiable d'une analyse.
- Vérifier le décompte annoncé contre le contenu réel du tableau.

## Étape 4, présenter à la personne responsable

Trois blocs, pas une longue liste de lignes :

1. ce qu'on sort du pipeline, une phrase de motif et un niveau de confiance par fiche ;
2. ce qui exige sa mémoire (notes trop courtes du type « pas de suite après RDV 1 », historique mail absent) ;
3. ce qui nous met en cause : familles jamais invitées à une session RDV 1 alors qu'elle était ouverte à leur année, promesses non tenues, retours de RDV vides.

Puis le trou de données et l'anomalie critique. Terminer par les arbitrages : 4 questions maximum, avec l'option recommandée en tête. Une question restée sans réponse ne vaut pas validation : ne rien appliquer et le dire clairement.

## Pièges

- Ne pas classer en abandon une famille dont l'année cible est future et qui n'a pas répondu à un mail d'information : c'est un dormant.
- `Retour RDV N = En attente` avec une date passée n'est pas forcément une anomalie : l'état porte l'étape attendue (une fiche en RDV 2 sans `Date RDV 2` est normale).
- La boîte Gmail ne couvre le recrutement qu'à partir de sa mise en place : pour les dossiers plus anciens, tout repose sur les notes Airtable, donc confiance basse et arbitrage explicite.
