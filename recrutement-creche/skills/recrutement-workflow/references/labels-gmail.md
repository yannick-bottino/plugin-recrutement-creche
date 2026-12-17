# Libellés Gmail du recrutement

## Libellés utilisés

| Paramètre | Rôle |
|---|---|
| `{{gmail.libelle_recrutement}}` | Libellé parent : tous les mails du recrutement |
| `{{gmail.libelle_candidats}}` | Familles candidates (fils traités) |
| `{{gmail.libelle_refus}}` | Familles désistées ou non retenues |
| `{{gmail.libelle_evenements}}` | Événements (portes ouvertes, réunions) |
| `{{gmail.libelle_menus}}` | Menus de la semaine envoyés par `{{emails.cuisine}}` |

Confirmer le nom exact d'un libellé (accents et esperluette compris) en listant les libellés du compte avant de le poser : on ne doit pas écrire dans `{{gmail.libelle_candidats}}` en croyant écrire dans `{{gmail.libelle_refus}}`.

## Règle de rangement d'un lot traité

Une fois tous les mails d'un lot traités, la personne veut qu'ils ne soient plus visibles dans la boîte de réception. Le lot se range donc : **lus, hors boîte de réception, libellé `{{gmail.libelle_candidats}}`**, sur **chaque** message du fil (les messages envoyés compris, sinon le fil n'apparaît pas en entier dans le libellé).

- Famille **désistée ou non retenue** dans le lot : `{{gmail.libelle_refus}}` au lieu de `{{gmail.libelle_candidats}}`, même nettoyage (lus, hors boîte de réception). Si la personne nomme elle-même une autre destination, la suivre et proposer `{{gmail.libelle_refus}}` en une ligne à la fin.
- Mail **interne** (de `{{direction.prenom}}`, `{{direction.fonction}}`) ou demande **hors familles** (candidature d'apprentie, stage) : reste dans `{{gmail.libelle_recrutement}}` seul, mais lu et sorti de la boîte de réception. Il ne reçoit jamais `{{gmail.libelle_candidats}}`.
- Les **résidus non lus d'un fil clos** se nettoient au passage : un fil clos est lu et sorti de la boîte de réception sur tous ses messages.
- **Reste non lu et dans la boîte de réception** : uniquement les dossiers réellement en attente d'une décision (par exemple un dossier en attente du retour de `{{direction.prenom}}`). Ne pas les ranger pour « faire propre » : le non-lu sert de rappel. Le dire explicitement en annonçant « lot clos ».
- Un prospect sans RDV 1 garde le seul libellé `{{gmail.libelle_recrutement}}`. Seule exception : la personne demande explicitement le rangement du lot traité, alors `{{gmail.libelle_candidats}}` s'applique.
- **Périmètre : les fils du lot, pas tous les fils du même dossier.** Partir des messages non lus du lot, puis ranger tous les messages de leurs fils. Un ancien fil du même dossier qui n'était pas dans le lot reçoit seulement `{{gmail.libelle_candidats}}`, sans toucher à son état de lecture.
- **Vérifier après rangement** en relisant par libellé (non lus portant `{{gmail.libelle_candidats}}`, messages encore dans la boîte de réception portant ce libellé) et annoncer le compte réel, pas une intention.

## Non lu ne veut pas dire en attente de réponse

Le rangement ci-dessus peut laisser des mails lus ou non lus déjà traités. Avant de traiter un mail non lu, vérifier qu'il n'a pas déjà sa réponse dans le fil :

1. Lire tous les messages du fil et leurs libellés.
2. Si un message envoyé du même fil est **postérieur** au mail non lu, le mail est traité : ne pas rédiger de second brouillon, le citer comme « répondu le JJ/MM à HH:MM ».
3. Ne pas se fier au seul état Airtable ni au compteur de non lus pour conclure qu'un lot est en attente. La question utile n'est pas « est-ce non lu ? » mais « y a-t-il un message envoyé plus récent dans le fil ? ».

Risque évité : répondre deux fois à une même famille.

## Relister après les envois

Un mail peut arriver pendant l'exécution d'un lot. Après la phase d'envoi, relister les non lus du libellé `{{gmail.libelle_recrutement}}` **avant** d'annoncer que le lot est clos, et présenter à part les mails arrivés en cours de route (brouillon créé, jamais envoyé sans accord).

## Interroger par libellé

- Le nom d'un libellé n'est pas déduit d'un identifiant simplifié (avec tirets et sans accents) : une recherche sur un nom approximatif renvoie zéro résultat alors que le dossier contient des non lus. Utiliser le nom exact du libellé, accents compris, ou son identifiant interne.
- Une recherche par libellé n'est **pas récursive** : chercher le libellé parent ne remonte pas les messages des sous-libellés. Un libellé ne correspond qu'à lui-même.

## Scanner un lot : trois sources, pas une

Un lot ne se lit pas que dans `{{gmail.libelle_recrutement}}`. Balayage minimal avant d'écrire un brief ou de conclure « rien de neuf » :

1. Les non lus de la boîte de réception (expéditeur, objet, date) : les familles écrivent souvent à l'alias `{{emails.recrutement}}` ou directement à `{{responsable.email}}` sans passer par le libellé.
2. Ce qui est déjà rangé dans `{{gmail.libelle_recrutement}}` sur les 7 derniers jours, lus compris.
3. **Les notifications de réservation de rendez-vous** (outil de prise de RDV en ligne) : les demandes de RDV 2 arrivent de l'outil de réservation sur `{{responsable.email}}`, **hors de tout libellé du recrutement**, souvent en double (une à la réservation, une « toujours en attente de validation »). Le RDV 1 ne passe pas par cet outil. Les oublier laisse une famille avec un créneau jamais validé. Contrôler le créneau réservé contre le créneau décrit dans le mail.
