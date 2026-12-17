# Mail à envoyer plus tard, relance finale, nomenclature des familles

## 1. Nommer une famille

- **À la personne responsable** : `<prénom enfant> (parent1/parent2)`, par exemple `Léo (Camille/Sami)`, `Inès (Julie/Marc)`, `bébé à naître (Julie/Marc)`. Jamais le nom de famille seul. Quand deux enfants portent le même prénom, ce format lève l'ambiguïté. Règle complète : `references/nomenclature-familles.md`.
- **Dans un mail à un tiers** (famille, direction, trésorerie) : pas de parenthèses. Écrire « la famille de Léo », « team Léo ».

## 2. « Envoie lundi à 8h » : le plugin ne programme pas

Le plugin ne programme aucun envoi. Quand la personne demande un envoi différé :

1. Créer le brouillon tout de suite, le présenter et le faire valider, puis lui indiquer où le retrouver. Elle le programme elle-même dans Gmail (envoi programmé), ou le fait envoyer plus tard en disant « envoie ».
2. Relire le brouillon : destinataire, copie, expéditeur, objet.
3. Noter dans `Prochaine action` que le brouillon est prêt et l'heure d'envoi voulue, puis l'envoi réel dans un second temps, une fois confirmé.

Piège : **le futur périmé.** Un mail différé doit être vrai **au moment où il part**, pas au moment où on l'écrit. Si le brouillon dit « je leur écris ce jour-là » et qu'une autre action (relance de la famille) est faite plus tôt, réécrire la phrase avant de programmer. Un mail validé dont un fait a changé doit être re-présenté, pas envoyé tel quel. Si un brouillon est retouché après validation, le faire valider de nouveau.

## 3. Relance finale avant de libérer une place

Quand une famille ne répond plus mais qu'une place est tenue pour elle, la dernière relance doit proposer une sortie explicite : réserver (lien de réservation en ligne) **ou** dire qu'ils ne continuent pas, en précisant que la place sera alors libérée pour une autre famille. Formulation type :

> Et si finalement vous ne souhaitez pas continuer, dites-le-moi aussi, sans gêne : je libère la place pour une autre famille, c'est plus simple que de la garder bloquée.

Ensuite, rappeler à la personne responsable, dix jours après, de vérifier le fil : en cas de silence, libérer la place et passer la fiche en `Désisté` avec le motif « Sans nouvelles » et une `Date de sortie`. Ne jamais modifier Airtable ni clôturer sans son accord.

## 4. Vérifier qui a un RDV 2 bis en attente

Question récurrente (« qui doit venir faire son RDV 2 bis ? »). Aucune fiche ne porte ce libellé : il faut croiser trois sources avant de répondre (cas détaillé : `references/rdv2bis-observation-equipe.md`).

- **Airtable** : les familles avec `Etat` = `RDV 3` (accord de principe) ou `Validé`, et une `Adaptation souhaitée` à venir, sont les seules candidates. Une observation jamais réservée apparaît dans `Prochaine action` (« observation non réservée », relances successives).
- **Agenda** : l'agenda partagé `{{calendrier.id}}` d'abord, puis l'agenda principal de la personne, où une observation a pu être posée à la main. Absence d'événement dans les deux = rien de calé.
- **Gmail** : recherche des mots « observation » ou « RDV2 bis » dans le fil de la famille.

Si les trois sources sont muettes, le dire franchement et proposer les candidats avec leurs prochaines étapes plutôt que de deviner. Rappel métier : une observation n'est **jamais** le {{direction.jour_absence}} (`{{direction.prenom}}` est absent).
