# Vérifier si une famille a été répondue et auditer le suivi du RDV 1

Demandes types : « traite les mails du recrutement », « j'ai oublié de répondre à des familles après le RDV 1 », « est-ce que j'ai eu des retours sur mes propositions de RDV 1 ? ».

## Piège principal : le libellé du recrutement ne contient pas tous les envois

Les réponses envoyées depuis l'alias `{{emails.recrutement}}` ne reçoivent pas toujours le libellé `{{gmail.libelle_recrutement}}`. Un scan par libellé seul fait croire qu'une famille n'a jamais eu de réponse.

Toujours croiser avec les envois : chercher dans **tous les messages** ceux envoyés depuis `{{emails.recrutement}}` depuis la date voulue. Une famille qui apparaît en non lu sans réponse peut avoir reçu sa réponse la veille, hors libellé (modèle de premier contact et créneau de RDV 1 proposé). Sans ce croisement, la conclusion est inversée.

## « Non lu » ne veut pas dire « en attente de réponse »

Un message déjà traité reste souvent non lu dans le libellé. Le vrai critère est : **non lu ET aucun message envoyé postérieur dans le même fil**.

1. Pour chaque message non lu, chercher un envoi postérieur dans le fil (même fil, date supérieure).
2. Aucun envoi postérieur : vraiment en attente, action à proposer.
3. Envoi postérieur : marquer lu, ajouter `{{gmail.libelle_candidats}}`, aucune action.

## Où vivent les événements de la crèche

Les rendez-vous de recrutement (RDV 1 collectif, RDV 2, RDV 3) sont dans l'agenda partagé du recrutement (`{{calendrier.id}}`), pas dans l'agenda principal de `{{responsable.prenom}}`. Une recherche sur l'agenda principal seul peut ne renvoyer aucun RDV 1 alors que la session existe.

Interroger l'agenda partagé, puis l'agenda principal. Et vérifier qu'un créneau proposé par mail a bien un événement d'agenda : un créneau peut être proposé à plusieurs familles sans qu'aucun événement n'existe.

## Audit après un RDV 1 (« j'ai oublié de répondre à des familles »)

1. Identifier qui était au RDV 1 : titre de l'événement d'agenda (`RDV1 - Recrutement - Léo (Camille/Sami) + Inès (Julie/Marc)`, voir `references/calendar-integration.md`) et mails de remerciement envoyés après.
2. Pour chaque famille du RDV 1 : chercher un envoi postérieur au RDV dans son fil.
3. `Retour RDV 1` vide **alors que la famille a écrit après le RDV** = le trou. Mettre `Retour RDV 1` à `OK` dès qu'elle confirme vouloir continuer, même si le RDV 2 n'est pas réservé (`Etat` reste `RDV 1`).
4. Vérifier les arbitrages en attente : un brouillon peut être bloqué sur l'avis de `{{direction.prenom}}`. S'il a répondu depuis, le brouillon est débloqué, le rédiger immédiatement. Le brouillon peut aussi avoir disparu : lister les brouillons avant de croire qu'il existe encore.
5. Mettre à jour `Email Parent 2` quand la famille l'envoie en cours de fil, puis le noter dans `Prochaine action`.

## Audit « retours sur les propositions de RDV 1 »

Croiser chaque créneau proposé dans les envois avec la réponse de la famille :

- **oui** : ranger les messages dans `{{gmail.libelle_candidats}}`, avancer l'étape.
- **non pour indisponibilité** (différent d'un désistement) : reste à réinviter, noter le jour et la plage horaire demandés dans `Prochaine action`. Un RDV 1 collectif ne se déplace pas pour une famille : on la réinscrit à la prochaine session qui tombe sur ses disponibilités.
- **non pour motif de fond** (âge minimum de `{{creche.age_minimum}}`) : clôture, fiche `Désisté`.
- **silence de 2 à 3 jours** : ce n'est pas un retour, ne pas relancer.

Piège : une famille peut avoir été invitée à un créneau qui ne correspond pas aux disponibilités qu'elle avait déjà exprimées (par exemple soirs de semaine, invitée un vendredi). Vérifier ses disponibilités dans `Prochaine action` avant de dire « aucun retour ».

## Sortie attendue

Répondre d'abord aux deux questions posées (familles oubliées, retours en attente), puis la liste des non lus classée, puis les brouillons en texte intégral (déjà créés dans leurs fils), avec « dis "envoie" » en clôture. Aucun envoi sans cet accord explicite.
