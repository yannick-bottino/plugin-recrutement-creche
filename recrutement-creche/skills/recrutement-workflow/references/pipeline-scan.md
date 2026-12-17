# Pipeline scan : vérification complète (complément du workflow)

## Mails de familles parfois SANS libellé du recrutement

Le scan des non lus du libellé `{{gmail.libelle_recrutement}}` ne suffit pas : certains mails entrants ne portent jamais le libellé (filtre Gmail non appliqué) et peuvent rester non traités pendant des semaines.

Recoupement par adresse de famille (toute la boîte, sans besoin du libellé) : boucler sur les adresses (Parent 1 et Parent 2) de chaque famille active, chercher les messages envoyés par ou à cette adresse, lire les plus récents. Vérifier aussi les non lus de la boîte de réception sans libellé, sur les 30 derniers jours (les réponses de familles non libellées y apparaissent ; écarter newsletters et mails personnels).

## `Prochaine action` peut être en retard

Ne jamais conclure « silence de la famille » sur la seule fiche Airtable : croiser avec le dernier message réel du fil Gmail (date et sens : envoyé ou entrant). Une famille peut avoir répondu alors que la fiche indique toujours « en attente ».

Inversement, une note datée peut porter une date antérieure au mail réel : ne conclure ni « doublon » ni « pas encore traité » sur la seule date de note. Croiser avec les messages envoyés du fil et le contenu du dossier Drive.

## Relance : brouillon et validation, jamais d'envoi automatique

La règle du brouillon d'abord (accord explicite avant tout envoi) s'applique aussi aux relances prévues à une date. Une relance (documents manquants, confirmation d'un créneau d'observation) se prépare ainsi : à la date voulue, vérifier le fil ; si les documents sont reçus, archiver dans le Drive, mettre à jour Airtable et le suivi, et faire un récap ; si absents, rédiger la relance, la PRÉSENTER et créer le brouillon (ne pas l'envoyer). Le plugin ne programme aucun envoi : voir `references/nomenclature-familles.md`, section « Mail à envoyer à une date ».

## Après traitement d'un fil

- Ajouter `{{gmail.libelle_candidats}}` et marquer lus les messages entrants (`references/labels-gmail.md`).

## La personne pense avoir déjà répondu, mais rien n'est parti

La conviction de la personne ne fait pas foi : vérifier avant de conclure. Un brouillon présenté en session précédente et resté sans validation (question sans réponse, changement de sujet) n'est PAS parti.

1. **Messages envoyés élargis** : chercher les messages envoyés aux DEUX adresses parents sur les 60 derniers jours. Une liste dont la taille est exactement la limite demandée est probablement tronquée : relancer avec une limite plus grande et comparer au nombre estimé de résultats.
2. **Messages envoyés par mots-clés** : nom de famille et mots de l'objet, pour attraper une réponse partie dans un autre fil.
3. **Historique de la conversation** : un brouillon « présenté, en attente d'accord » suivi d'un silence ou d'un changement de sujet = PAS envoyé. Le récupérer (il est déjà calé sur le ton du fil) et le re-présenter.
4. Si la personne a répondu hors mail (téléphone, vive voix, SMS), elle le dira : mettre la fiche Airtable à jour et ne PAS envoyer.

Un silence de question (délai dépassé) n'est pas une validation : ne rien envoyer, tracer dans Airtable « brouillon présenté, en attente de validation » et re-présenter le brouillon au prochain tri.

## Troncature des recherches Gmail

Quand le nombre de résultats renvoyé est exactement égal à la limite demandée, la liste est probablement tronquée : relancer avec une limite plus grande et comparer le nombre estimé de résultats. Critique pour reconstruire une chronologie de fil complète (sens envoyé ou entrant).

## Point futur convenu avec une famille : rappel dans l'agenda

Quand une réponse envoyée fixe un point à une échéance lointaine (par exemple « on fait le point aux vacances scolaires »), créer un rappel d'agenda :

1. Agenda du recrutement (`{{calendrier.id}}`), titre `Rappel - <prénom enfant> (parent1/parent2)`, horodaté (en fin de journée pour un mail ou un appel famille), avec la description du contexte complet (fil Gmail, contact, décision attendue) et des rappels. Choisir une date dans la fenêtre convenue ; vérifier les dates réelles des vacances scolaires avant de caler.
2. Si la personne tient une liste de tâches, lui proposer d'y ajouter la tâche avec la même échéance : l'événement est le déclencheur visible, la tâche porte le contexte actionnable.

## État des fils AVANT d'écrire un point de situation ou un brief

À faire avant de rédiger un point de situation, pas après :

1. Lister les non lus du libellé `{{gmail.libelle_recrutement}}`.
2. Regrouper par fil (le lot réel = des fils, pas des messages), puis lire pour chaque fil les en-têtes de tous les messages (expéditeur, destinataire, date, libellés, en repérant les messages envoyés). Le **dernier message du fil et son sens** donnent le verdict : dernier = envoyé, on attend la famille, on ne rédige rien ; dernier = entrant, on attend notre réponse, chiffrer le délai.
3. Écrire ce tableau sous un titre explicite (« état vérifié le JJ/MM ») en le marquant **« point de départ, pas une source »**, avec comme règle n°1 de tout revérifier (corps du message complet et messages envoyés élargis avant toute conclusion).
4. Ne pas confondre non lus et travail : plusieurs messages non lus peuvent ne correspondre qu'à quelques dossiers réellement en attente. Les non lus anciens d'un fil clos sont des résidus de lecture, à signaler comme tels et à ne pas traiter.
5. Relire les brouillons Gmail existants et le champ `Prochaine action` : ils contiennent les promesses déjà faites aux familles (créneaux, dates, informations demandées), sans quoi les réponses suivantes seraient incohérentes avec ce qui est parti.

## Passe de nettoyage du pipeline

Demande type : « fais une passe de nettoyage de l'Airtable, dis-moi quels candidats on peut classer abandonnés ». Méthode complète (états, critères d'abandon, motifs, application, mode de validation) : `references/nettoyage-pipeline-airtable.md`.
