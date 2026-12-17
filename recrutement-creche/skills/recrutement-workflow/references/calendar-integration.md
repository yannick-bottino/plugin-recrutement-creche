# Agenda Google : événements de recrutement

## Agenda cible

Les rendez-vous de recrutement se créent dans l'agenda partagé `{{calendrier.id}}`, jamais dans l'agenda principal de la personne. Avant de conclure qu'un événement n'existe pas, lister aussi l'agenda principal : un événement peut y avoir été posé à la main.

## Règles communes

- **Corriger l'événement existant, ne pas en créer un second.** Avant toute création, lister les événements de la fenêtre du rendez-vous : des placeholders existent souvent déjà. Les mettre à jour (titre, description) évite le doublon. Retirer du titre une famille qui s'est désistée.
- **Vérifier les conflits** : lister les événements du jour avant de créer.
- Fuseau horaire : celui de la crèche (`{{creche.fuseau}}`), avec la date et l'heure locales.
- **Titre** : `RDVn - Étape - <prénom enfant> (parent1/parent2)`, le format de `references/nomenclature-familles.md`. Une session collective liste les familles : `RDV1 - Recrutement - Léo (Camille/Sami) + Inès (Julie/Marc)`.
- Rappels : deux rappels, 30 et 10 minutes avant.
- Un événement est un engagement dans l'agenda de la personne responsable : ne pas fixer une date que la famille n'a pas confirmée par écrit et que la personne n'a pas validée.

## RDV 1 (visio collective)

- Soirée, à partir de `{{rdv.horaire_visio}}`, durée environ 1h à 1h30, visio sur `{{rdv.lien_visio}}`.
- Titre : `RDV1 - Recrutement - Léo (Camille/Sami)`, ou la liste des familles pour une session collective.
- Le RDV 1 ne passe pas par l'outil de réservation en ligne : l'événement se crée à la main.
- Description : objet (présentation du fonctionnement, engagement parental, projet pédagogique), lien de visio, famille, enfant et date de naissance.

## RDV 2 (observation à la crèche)

- Pas de lien de visio : le rendez-vous a lieu à `{{creche.adresse}}`.
- Titre : `RDV2 - Présence à la crèche - Léo (Camille/Sami)`.
- Horaires : {{rdv.horaire_observation}}, en semaine, sauf autre créneau proposé par l'outil de réservation en ligne.
- Description : les consignes pratiques du modèle de mail `{{modeles.confirmation_rdv2}}` (table des modèles).
- Jamais le {{direction.jour_absence}} (voir `references/calendrier-creche.md`).

## RDV 3 (visio de validation avec une professionnelle)

Visio de validation avec une professionnelle de l'équipe ou externe, pouvant regrouper plusieurs familles le même soir.

- Titre : `RDV3 - Validation - Léo (Camille/Sami)`.
- Horaires : à partir de `{{rdv.horaire_visio}}`, une heure par famille, deux familles au plus.
- Lien de visio toujours présent dans la description, avec la liste des familles et l'heure de chacune.
- **Créer d'abord l'événement sans invité, puis ajouter la professionnelle comme invitée après validation de la personne responsable** : ajouter un invité envoie une invitation par mail.

## Créneaux d'adaptation disponibles

Croiser les dates d'adaptation souhaitées des familles actives (`Etat` = `Validé`, `En adaptation` ou `Intégré`) avec l'agenda, trier par date pour repérer les fenêtres libres. Une adaptation dure environ deux semaines : espacer d'au moins une semaine entre deux adaptations (règles complètes dans `references/calendrier-creche.md`).
