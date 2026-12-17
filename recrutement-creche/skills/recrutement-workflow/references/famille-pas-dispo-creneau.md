# Famille pas disponible sur le créneau proposé

Workflow quand une famille refuse la visio de RDV 1 proposée et indique d'autres disponibilités.

## Vérifier si le créneau refusé est collectif

Le créneau proposé est souvent une **visio collective** : elle réunit plusieurs familles et apparaît comme un événement `RDV1 - Recrutement - Léo (Camille/Sami) + Inès (Julie/Marc)` dans l'agenda `{{calendrier.id}}`. Une famille qui la refuse ne peut donc pas être « décalée » dessus, et il n'existe souvent aucun autre créneau programmé derrière.

1. Lister l'agenda partagé sur la semaine pour retrouver l'événement RDV 1 et savoir qui d'autre y est inscrit.
2. Lister les soirs libres de la personne responsable sur la même fenêtre : la réponse dépend de son agenda, pas du pipeline.
3. **Ne pas fixer soi-même la date de substitution.** C'est un engagement dans l'agenda de la personne responsable. Livrable attendu : le brouillon « accusé de réception + explication du RDV 1 collectif + retour dès qu'une session est fixée », créé dans le fil et présenté.

### Aucun RDV 1 individuel

Le RDV 1 est une **session collective** : la personne responsable mutualise plusieurs familles sur un même créneau, en soirée, dans le cadre de son rôle de parent bénévole. Elle n'est **pas en mesure de proposer un RDV 1 individuel**, quelle que soit la contrainte de la famille. Une famille qui demande un créneau personnel reçoit cette explication clairement, plus le rappel que ce rendez-vous est **obligatoire pour poursuivre le processus** (la visite, deuxième étape, vient après).

Ne pas proposer de créneau en tête-à-tête : la seule réponse possible est « je reviendrai vers vous dès qu'une nouvelle session sera fixée », sans date ni jour promis, même quand la famille a donné ses disponibilités.

Ne jamais écrire qu'on « note leurs disponibilités » : c'est la personne responsable qui donne le créneau, pas la famille qui impose le sien. Reformulation correcte : « je reviendrai vers vous avec plaisir dès qu'une nouvelle session sera fixée en soirée ».

Quand une seule session est programmée, le dire tel quel : « à ce jour, une seule session est programmée, le vendredi à `{{rdv.horaire_visio}}` ».

Registre : celui du fil de la famille (il prime sur `{{style.adresse_familles}}`).

## Mises à jour Airtable

Écritures en lecture puis écriture (`references/airtable-rest-api.md`) :

- `Retour RDV 1` = **En attente** (pas Négatif : la famille reste candidate).
- `Date RDV 1` = **vidée** : le créneau n'est pas confirmé, une date qui reste affichée laisse croire que la famille est inscrite à la session. Le créneau refusé se raconte dans `Notes famille`.
- `Notes famille` : bloc daté `[JJ/MM]` avec le créneau proposé, le refus, les disponibilités **telles quelles** (jours et plages) et l'action suivante.
- `Prochaine action` : entrée datée, séparée par ` | `.
- Compléter au passage une information de dossier manquante que la famille a déjà donnée dans un mail antérieur du fil (par exemple la date d'entrée souhaitée).

## Nommer un champ quand le connecteur ne rend que des identifiants

Certains connecteurs renvoient les valeurs par identifiant de champ, sans le nom. Dans ce cas :

1. Lire le schéma de la table : il donne le type, les options des champs à choix et les **formules**. Une formule qui référence deux champs date révèle leur rôle (la différence entre une date de naissance et une autre date désigne la date d'entrée souhaitée).
2. Pour un champ texte dont on ignore le rôle, filtrer sur les fiches où il est rempli et lire cinq fiches d'autres familles : la nature des valeurs tranche (des motifs de départ = `Motif clôture`, des blocs datés = `Notes famille`).
3. Confirmer une date par recoupement sur des fiches connues plutôt que par déduction depuis le schéma.

Le schéma de la table est décrit dans `references/airtable-schema.md`.
