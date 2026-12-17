# Skill : recrutement-workflow

# Recrutement des familles, {{creche.nom}}

> **Paramètres.** Avant toute action, charger les paramètres de la crèche avec le skill `configuration`
> (section A). Chaque `{{clé}}` de ce fichier désigne une valeur de la table Airtable `Paramètres`. Si le
> plugin n'est pas encore configuré, proposer de lancer la configuration.

## Contexte

{{creche.nom}} est une {{creche.type}} ({{creche.ville}}, {{creche.capacite}} places). {{responsable.prenom}}
{{responsable.nom}}, {{responsable.fonction}}, gère le recrutement des familles. Les familles écrivent à la crèche
ou téléphonent. Le parcours compte trois rendez-vous avant la validation. Ce skill décrit le pipeline, les
règles à ne jamais enfreindre et les procédures courantes. Tout ce qui est trop détaillé se trouve dans
`references/` (index en fin de fichier).

Coordonnées utiles : adresse {{creche.adresse}}, téléphone {{creche.telephone}}, site {{creche.site_web}}.
Alias d'envoi des mails de recrutement : {{emails.recrutement}}.

## Outils nécessaires

Le skill décrit des actions, pas des commandes. Chaque plateforme les relie à son connecteur.

| Besoin | Action attendue |
|---|---|
| Airtable (base `{{airtable.base_id}}`) | Lister, chercher, lire, créer et modifier des fiches de la table familles ; lire la table des modèles ; ajouter un commentaire à une fiche |
| Gmail | Chercher des fils, lire un fil entier, créer un brouillon de réponse dans un fil, appliquer un libellé, lire les pièces jointes |
| Google Drive | Chercher, créer un dossier, copier un fichier, déposer un fichier, régler le partage d'un fichier |
| Google Agenda (agenda `{{calendrier.id}}`) | Lister les événements, vérifier les conflits, créer un événement avec invités |
| Lecture de documents | Lire des PDF et des images (extraction du texte, puis lecture visuelle des scans) |

Si un outil manque, dire lequel et proposer ce qui reste possible. Ne jamais inventer un résultat.

## Garde-fous (obligatoires, sans exception)

Ces règles s'appliquent à toute tâche, quel que soit le sujet. Les relire avant de présenter un brouillon.

1. **Brouillon d'abord.** Le plugin rédige la réponse, la présente dans la conversation et crée le brouillon dans le bon fil Gmail. Il ne l'envoie qu'après un accord explicite (« envoie ») de la personne responsable. Si la plateforme ne permet pas l'envoi, la personne envoie elle-même depuis Gmail. Aucun mode ne suspend cette règle, y compris pour un envoi programmé (le plugin ne programme rien). Si l'application affiche une demande de confirmation avant l'envoi, la laisser à la personne : ne jamais chercher à la contourner.
2. **Expéditeur.** Tout mail à une famille part de l'alias {{emails.recrutement}}, jamais de l'adresse personnelle
   de {{responsable.email}}. L'adresse personnelle n'apparaît dans aucun mail famille, pas même en copie : quand
   un suivi demande une copie, c'est l'alias. Après création du brouillon, vérifier l'expéditeur et les
   destinataires (À et Cc) sur le brouillon lui-même. Si l'expéditeur est faux, supprimer le brouillon et le
   refaire. Exception : un professionnel extérieur qui aide au RDV 3 n'est pas une famille, il reçoit son
   message de la personne responsable.
3. **Urgence d'abord (règle transverse).** Avant toute classification d'un mail, chercher : problème concernant
   un enfant (santé, sécurité, accident), plainte d'un parent, échéance de la collectivité, de la CAF, de la PMI
   ou de l'ARS, urgence administrative. Si oui : mode `[URGENT]`, résumé en 2-3 lignes, aucune action
   automatique, la personne responsable décide.
4. **Croiser avant d'agir.** Avant toute réponse ou action sur une famille : lire la fiche Airtable, lire le
   **fil Gmail entier** (pas le dernier message), vérifier les envois déjà partis (a-t-on déjà répondu ?) et les
   deux agendas de rendez-vous. Un message non lu ne prouve pas qu'une action est due. Un silence ne prouve pas
   qu'un mail n'est pas parti.
5. **Vérifier la fiche avant d'écrire à une famille.** Contrôler : genre, date de naissance, adresse, email du
   parent 2, téléphones des deux parents, professions. Pour chaque champ vide, **ajouter la demande dans le mail
   en cours**, jamais dans un mail séparé. Formule : « Au passage, j'en profite pour vous demander [infos] afin
   de compléter votre fiche. » Une famille donne souvent ces informations dans ses premiers mails sans qu'elles
   aient été saisies : les recopier dans la fiche.
6. **Bascule d'état automatique.** `Retour RDV 1` = OK et `Etat` encore RDV 1 : passer `Etat` à RDV 2. `Retour RDV 2`
   = OK et `Etat` encore RDV 2 : passer `Etat` à RDV 3. Sans attendre qu'on le demande, même si le RDV suivant est
   lointain.
7. **Cohérence des dates.** `Retour RDV X` ne peut pas être OK si `Date RDV X` est dans le futur. Si on le
   détecte : remettre le retour à En attente, le signaler, et ne pas s'appuyer sur cette valeur pour une bascule.
8. **Nommer une famille** par le prénom de l'enfant suivi des prénoms des parents entre parenthèses :
   `<prénom enfant> (parent1/parent2)`, par exemple `Léo (Camille/Sami)`. Enfant à naître :
   `bébé à naître (Julie/Marc)`. Jamais le nom de famille seul pour désigner une famille. Vaut pour les réponses,
   les récaps, les titres d'événements d'agenda et les notes Airtable. Dans un mail à la famille, parler « des
   parents de Léo », pas « de Léo ».
9. **Mise à jour à la vice-trésorerie.** Quand une fiche change sur un critère que suit la vice-trésorerie
   (premier jour d'adaptation fixé ou modifié, avis d'imposition reçu, RIB des parents reçu, `Etat` passé à
   Validé, En adaptation ou Intégré), préparer un **mail de mise à jour** (brouillon) à {{emails.vice_tresorerie}},
   depuis l'alias de recrutement, pas seulement un commentaire Airtable. Ne jamais répondre à sa place sur la
   fiscalité ou la facturation. Voir `references/contraintes-vice-tresorerie.md`.
10. **Aucun virement avant le RDV 3 validé.** Ne jamais envoyer de coordonnées bancaires ni encourager un
    paiement avant la validation officielle. Si la famille a déjà reçu les montants, lui dire de ne pas virer
    maintenant.
11. **Données personnelles.** Ne jamais copier de données sensibles (revenus, santé, pièces d'identité) dans un
    mail, un commentaire ou un récap. Dire qu'une pièce est reçue ou manquante, pas ce qu'elle contient.
12. **Ne rien inventer.** Variable de modèle inconnue : la laisser entre accolades et la signaler. Date ou
    créneau inconnu : ne pas en proposer.

## Pipeline et états

```
Prospect > RDV 1 > RDV 2 > RDV 3 > Validé > En adaptation > Intégré > Alumni
                  sorties possibles : Suspendu, Désisté, Non retenu
```

| Etat | Sens |
|---|---|
| Prospect | Premier contact, RDV 1 pas encore fait |
| RDV 1 | Visio d'information fixée ou faite |
| RDV 2 | Observation à la crèche fixée ou faite |
| RDV 3 | Visio de décision fixée ou faite |
| Validé | Admission décidée, dossier d'inscription en cours |
| En adaptation | Adaptation commencée |
| Intégré | Enfant accueilli |
| Alumni | A quitté la crèche |
| Suspendu | En pause décidée, pas un cimetière |
| Désisté | La famille renonce |
| Non retenu | La crèche ne donne pas suite |

Il n'existe pas d'état Abandonné. Un abandon s'écrit `Désisté` avec `Motif clôture` et `Date de sortie` (silence après la relance finale : motif « Sans nouvelles »). Un
silence n'est pas un abandon tant que la fenêtre d'accueil est ouverte : c'est un dossier dormant. Voir
`references/nettoyage-pipeline-airtable.md`.

### Les trois rendez-vous

| RDV | Format | Horaire | Participants | Lieu |
|---|---|---|---|---|
| RDV 1 | Visio d'information, souvent collective | `{{rdv.horaire_visio}}`, environ 1h30 | Les deux parents | `{{rdv.lien_visio}}` |
| RDV 2 | Observation à la crèche | `{{rdv.horaire_observation}}`, toujours cet horaire | Parents et enfant | {{creche.adresse}} |
| RDV 3 | Visio de décision | `{{rdv.horaire_visio}}`, environ 1h30 | Les deux parents et un professionnel de la crèche | `{{rdv.lien_visio}}` |

Règles de calendrier :

- Le RDV 2 se tient toujours à l'horaire ci-dessus. Si l'outil de réservation affiche un autre créneau, écrire
  l'horaire de la crèche dans le mail de confirmation.
- Observation (RDV 2 bis) et premier jour d'adaptation : **jamais le jour d'absence de la direction**
  (`{{direction.jour_absence}}`), car {{direction.prenom}}, {{direction.fonction}}, veut être présent. Vérifier le
  jour de la semaine de chaque date proposée. Proposer un autre jour. Si la famille a choisi elle-même un tel
  jour, ne pas s'excuser : expliquer la contrainte et la laisser choisir une autre date.
- Dans un mail aux familles, présenter {{direction.prenom}} comme « {{direction.fonction}} de la crèche », jamais
  comme « mon collègue ».
- La crèche ferme chaque été : {{creche.fermeture_estivale}}. Aucun RDV 2 ni RDV 3 pendant la fermeture. Voir
  `references/calendrier-creche.md`.
- Tout RDV confirmé est ajouté à l'agenda partagé de recrutement (`{{calendrier.id}}`), jamais à l'agenda principal,
  après vérification des conflits. Titre : `RDV1 - Recrutement - Léo (Camille/Sami)` (RDV 2 :
  `RDV2 - Présence à la crèche - …`, RDV 3 : `RDV3 - Validation - …`), conforme au garde-fou 8. Ajouter un invité
  envoie une invitation par mail : le faire seulement après validation. Voir `references/calendar-integration.md`.
- Une famille qui annule ou n'est pas disponible : voir `references/famille-pas-dispo-creneau.md`.

### Critères du RDV 3

Validation si : les deux parents sont présents (ou la personne responsable accepte un seul parent), le
professionnel de la crèche donne un avis favorable, `Retour RDV 2` est OK, et la décision est collective. Après
décision : **Validé** (la fiche passe à Validé, renseigner `Adaptation souhaitée`) ou **Non retenu** (remplir
`Motif clôture`). Les quatre types de décision et leurs mails sont dans `references/post-rdv3-traitement.md`.

## Classification des mails entrants

Après le contrôle d'urgence (garde-fou 3), ranger chaque mail dans une de ces catégories :

| Catégorie | Signal | Suite |
|---|---|---|
| Nouvelle demande | Famille inconnue qui se renseigne | Fiche Prospect, mail de premier contact |
| Réponse RDV 1 | Famille dit oui, non ou pas disponible | Confirmation, ou voir famille pas disponible |
| Intérêt après RDV 1 | « Je veux bien aller plus loin » | Mail de réservation du RDV 2 (pas un lien de RDV 1) |
| Retour après RDV 2 | La famille écrit spontanément | Annonce du RDV 3 |
| Pièces du dossier | Pièces jointes d'une famille Validé | Rangement et suivi, voir Dossiers |
| Désistement | La famille renonce | Voir Désistement |
| Interne | Trésorerie, secrétariat, direction, vice-trésorerie | Ton interne, voir Style |
| Collectivité | Commission d'attribution | `references/commission-creches-mairie.md` |
| Sans suite | Newsletter, publicité | Ignorer, ne pas confondre avec un mail de famille |

Périmètre de lecture : commencer par les non-lus du libellé `{{gmail.libelle_recrutement}}`, puis élargir. **Ne
jamais conclure d'un scan du libellé qu'une famille est sans réponse** : certaines réponses arrivent sans libellé
ou à une autre adresse, et les envois de l'alias ne portent pas toujours le libellé. Balayer aussi les non-lus
récents de toute la boîte et croiser chaque famille active avec son fil. Chercher les pièces jointes dans tous
les fils de l'expéditeur, pas seulement le fil suivi. Procédures complètes : `references/triage-inbox-general.md`,
`references/pipeline-scan.md`, `references/verifier-reponses-et-suivi-rdv1.md`.

Pièges de lecture :

- Un fil se lit en entier. Le dernier message n'est pas l'état du dossier : croiser avec `Etat`,
  `Prochaine action` et `Notes famille`.
- Avant de répondre à un mail non lu, vérifier s'il a déjà reçu une réponse. Si oui, ne rien envoyer et voir si la
  famille a confirmé la proposition (sinon c'est une relance, pas une réponse).
- Les mails HTML sans partie texte semblent vides : lire la version HTML.
- Se méfier d'un brouillon « non envoyé » dans Airtable : vérifier dans le fil si le mail est parti.

## Rechercher une famille

1. Chercher **par prénom de l'enfant ET par noms des parents**, pas seulement par email d'expéditeur.
2. Vérifier les trois champs **From, Cc et To** : le second parent est souvent en copie ou écrit d'une autre
   adresse.
3. Formule par email : `OR({Email Parent 1}='x', {Email Parent 2}='x')`. Autres formules (téléphone, prénom, nom de
   famille) dans `references/airtable-schema.md`.
4. Plusieurs résultats pour un prénom courant : vérifier `Nom de famille` et `Etat` sur chacun. Deux familles
   peuvent avoir un enfant du même prénom dans la même promo : ne jamais attribuer un fil à une famille sur un
   prénom seul, lire les expéditeurs et signatures réels.
5. Même `Nom de famille` que la fiche trouvée : fratrie possible. Mettre à jour la fiche existante si c'est le
   même enfant, créer une fiche si c'est un autre enfant de la fratrie, et le noter.

## Créer et mettre à jour une fiche

Création : prénom de l'enfant et email du parent 1 obligatoires, nom de famille recommandé. Sinon demander. Champs
de départ : `Etat` = Prospect, `Source`, `Année cible`, `Prochaine action`. Déduire `Tranche d’âge` et `Catégorie`
de l'âge. Mettre le contexte et la date de la demande dans `Notes famille`.

Règles d'écriture (détail dans `references/airtable-schema.md`) :

- Ne jamais écrire `Age (mois)` ni `Age a l'adaptation (mois)` : ce sont des formules.
- Champs à choix : nom de l'option en clair. `Année cible` est une liste : `["AAAA-AAAA"]`.
- Une écriture remplace tout le champ. Pour `Notes famille` et `Prochaine action` : lire, concaténer l'ancien
  contenu et la nouvelle entrée datée, écrire, relire.
- Pistes d'audit : à chaque changement d'état, écrire dans `Prochaine action` une ligne datée
  `[AAAA-MM-JJ] Etat : ancien > nouveau`.
- Un âge lu dans Airtable peut être l'âge à l'entrée : le croiser avec la date de naissance et la date du jour.
- Une date d'adaptation saisie dans Airtable peut différer de celle du contrat d'accueil du dossier : signaler
  tout écart.

À chaque confirmation, report ou tenue de RDV, mettre la fiche à jour : `Etat`, `Date RDV X`, `Retour RDV X`,
`Prochaine action`, puis l'agenda. Voir `references/fiche-famille-maj-post-rdv.md`.

Analyse détaillée d'une famille demandée : ajouter le résultat en **commentaire** de la fiche, au format
`[date] Analyse : <enfant> (parent1/parent2)`, puis une chronologie (`JJ/MM : événement`) et un profil en
2-3 lignes.

## Modèles de mails

Les modèles sont dans la table des modèles (`{{airtable.table_templates}}`), champs `Objet` et `Corps`. Chaque
modèle se retrouve par la clé `modeles.*` des paramètres (valeur : son `Nom du template` exact, qui peut différer
du nom standard si la crèche avait déjà ses modèles).

**Règle de priorité.** Le modèle de la base Airtable fait toujours foi. Le relire dans Airtable à chaque
rédaction, jamais une version mémorisée. Le texte de repli du plugin ne sert que si le modèle est introuvable :
l'assistant le dit alors explicitement et propose de refaire le rapprochement des modèles (skill `configuration`)
ou d'ajouter le modèle.

| Étape | Modèle (clé) | Usage |
|---|---|---|
| Premier contact | {{modeles.premier_contact}} | Présentation, process en 3 étapes, demande d'infos |
| RDV 1 | {{modeles.confirmation_rdv1}} | Date, heure, lien de visio, documents |
| RDV 2 | {{modeles.reservation_rdv2}} | Lien de réservation `{{rdv.lien_reservation_rdv2}}` |
| RDV 2 | {{modeles.confirmation_rdv2}} | Horaire, adresse, consignes pratiques |
| RDV 2 vers RDV 3 | Aucun modèle | Mail de transition, voir ci-dessous |
| RDV 3 | {{modeles.confirmation_rdv3}} | Date, lien, participants (mail groupé possible) |
| Inscription | {{modeles.confirmation_inscription}} | Documents, modalités, planning |

Règles d'adaptation :

- Remplacer les variables par les données réelles. Variable inconnue : la conserver et la signaler.
- Accorder le genre de l'enfant (fille : « votre fille », « la petite » ; garçon : « votre fils », « le petit »).
- Conserver tous les liens du modèle tels quels.
- Inclure la date du RDV quand elle est connue.
- Modèle absent ou illisible : rédiger un brouillon libre cohérent et le dire.
- Si le modèle manque un élément (lien de réservation absent), chercher la bonne formule dans les mails déjà
  envoyés.
- Un lien Drive ou Google envoyé à une famille doit être partagé « toute personne disposant du lien », en
  lecture seule. Pour un document Google natif, utiliser le lien en mode lecture et non en mode édition.
  Documents à lier systématiquement dans le dossier d'inscription : dossier d'inscription, questionnaire,
  projet pédagogique, règlement intérieur. Exception : le questionnaire est envoyé en **copie** nommée au nom de la
  famille (jamais l'original), avec un accès **éditeur** donné aux deux parents, sinon la famille ne peut pas le
  remplir (`references/filoue-questionnaire.md`). Le projet pédagogique se joint en PDF au premier contact et à
  l'annonce du RDV 3, et se partage en lien Drive dans le dossier d'inscription.

### Premier contact et confirmation du RDV 1

- Une famille qui confirme le RDV 1 sans avoir reçu de mail reçoit **un seul mail** qui réunit : la confirmation
  du créneau (date, heure, lien), la description du process en 3 étapes (dans le corps, pas en pièce jointe) et la
  demande des informations manquantes (naissance de l'enfant, professions, adresse, mode de garde actuel).
  Ne jamais envoyer une confirmation seule puis un second mail.
- Première demande par mail : si l'enfant est né et l'entrée est dans moins de 12 mois, répondre avec le modèle de
  premier contact (process, prochain RDV 1 quand il sera fixé, sans proposer de date qu'on n'a pas). Futurs
  parents ou entrée dans plus de 12 mois : même modèle complet, sans brusquer, mise en liste d'attente pour le
  prochain RDV 1, `Année cible` = année d'entrée prévue.
- Entrée à l'automne et fermeture estivale : proposer deux options en les présentant comme un choix, pas un
  problème : calendrier serré avant la fermeture (RDV 1, 2 et 3 en quelques jours), ou RDV 2 et 3 à la
  réouverture. Citer la date précise du prochain RDV 3 quand elle existe.
- Famille recommandée par des parents de la crèche : `Source` = Bouche-à-oreille, noter l'enfant référent.
- Prospect entrant par téléphone : créer la fiche (Prospect, `Source` = Contact direct), préparer un **SMS projet**
  court (présentation, suite par email, alias {{emails.recrutement}}, demande de l'adresse mail) que la personne
  envoie elle-même, puis mettre à jour `Prochaine action`. À la réponse, compléter la fiche et envoyer le mail.

### Après le RDV 1 : réservation du RDV 2

1. Contrôler `Etat` : une famille qui a fait le RDV 1 reçoit le lien du RDV 2, jamais le lien de visio. Une
   famille avec RDV 1 OK sans mail de RDV 2 dans le fil est une action prioritaire.
2. Lire 2-3 messages du fil pour caler le registre et la signature.
3. Charger le modèle de réservation, remplacer `{Parent 1}` et `{Enfant}`, créer le brouillon dans le fil.
4. Valider avec la personne responsable avant tout envoi.
5. Mettre à jour la fiche, informer la direction si la crèche le demande ({{direction.prenom}}).
6. Un créneau choisi sur l'outil de réservation peut être **en attente de validation** et absent de l'agenda :
   chercher aussi les notifications « attend votre validation » avant de dire que la famille n'a pas réservé.

Confirmation du RDV 2 : reprendre les consignes pratiques du modèle `{{modeles.confirmation_rdv2}}` de la table des
modèles, qui contient les consignes propres aux locaux de la crèche. Ne pas les recopier de mémoire.

### Après le RDV 2 : annonce du RDV 3

- **Cas standard** (RDV 3 le lendemain ou plus tard) : saluer le retour positif **de l'équipe** (jamais d'une
  seule personne), dire que l'enfant s'est senti à l'aise, formuler au conditionnel (« si c'est toujours OK pour
  vous »), donner date, heure, lien de visio, durée, présence des deux parents, rappeler qu'un membre de
  l'équipe sera présent, joindre le projet pédagogique (PDF). Date du RDV 3 en gras (mail HTML). Fermeture : « À très
  vite ».
- **Cas même jour** (RDV 2 le matin, RDV 3 le soir) : ne pas utiliser le modèle standard. Pas de « d'hier », pas
  de retour d'équipe, pas de « si c'est toujours OK » (la famille vient de dire oui). Inviter à la session du
  soir, fermer par « On se retrouve ce soir ! ». Vérifier que la famille lira le mail à temps, sinon la prévenir
  par téléphone.
- **La famille écrit la première** : pas de retour d'équipe à inventer, accuser réception, confirmer le RDV 3,
  passer `Retour RDV 2` à OK et `Etat` à RDV 3.
- Quand la personne responsable ne peut pas être présente, dire qui mène le RDV 3.
- RDV 3 collectif : même lien et même horaire pour toutes les familles ; mettre à jour le brief du professionnel.
- Un professionnel extérieur qui rejoint le RDV 3 reçoit un brief en trois blocs (déjà validés, RDV 3 du jour,
  après RDV 2), le lien de la base Airtable, et est ajouté comme invité de l'événement après validation de la personne responsable (l'invitation part
  par mail). Ton détendu, remerciement explicite.

## Dossiers d'inscription

Suite après la validation : mail avec pièces jointes ou liens, identification de la fiche, dossier Drive de la
famille (sous `{{drive.dossier_familles}}`, un sous-dossier par promo puis par enfant), dépôt des pièces, mise à
jour de `Dossier Drive` et `Suivi GSheet`, analyse de complétude, relance.

- Rangement des pièces reçues : relister le dossier après dépôt pour vérifier. Une famille peut envoyer en
  plusieurs messages : tout ranger dans le même dossier enfant. Boucle de tri : `references/rangement-pj-recues.md`.
- Archivage Gmail vers Drive et vérification complète d'un dossier : utiliser les skills `archivage-dossier` et
  `verification-dossier`. **Toujours charger `verification-dossier` avant d'analyser un dossier reçu.**
- Une pièce lisible à l'œil peut être invisible à l'extraction de texte (scans, photos, annotations) : lire
  visuellement avant de conclure « manquant » ou « non signé » (`references/verification-pieces-visuelle.md`,
  `references/parsing-pieces-photographiees.md`, `references/ocr-phone-photos.md`).
- Feuille de suivi : lire la feuille entière avant d'écrire une cellule (les lignes vides décalent la
  numérotation), n'écrire que la cellule visée (`references/gsheet-suivi-dossier.md`).
- Famille qui répond « aucun document n'était joint » : vérifier dans le message envoyé si les pièces y étaient,
  s'excuser en une phrase, renvoyer les pièces dans le même mail.
- Avant de relancer pour pièces manquantes : chercher `from:<famille>` récent dans tous les fils et toutes les
  adresses de la crèche.
- Nouveau document du secrétariat à ajouter au dossier : le déposer dans `{{drive.dossier_modeles_inscription}}`
  puis mettre à jour la checklist du skill `verification-dossier`.
- Point de complétude des dossiers Validé : `references/etat-completude-dossiers.md`,
  `references/point-completude-dossiers.md`. Liste des pièces : `references/checklist-dossier.md`.
- Dossiers Drive et modèles : `references/drive-folders.md`.

## Relances

- **Prospect sans réponse** : une fiche Prospect sans `Date RDV 1` depuis plus de 7 jours est candidate à une
  relance. La signaler dans le rapport. Ne pas rédiger de brouillon sans demande, la personne responsable décide.
- **Pièces manquantes** : suivre `references/relance-famille.md`. Pas de puces, une seule phrase d'excuse,
  rassurer une famille qui s'est excusée, registre du fil.
- **Deuxième relance** (la première est restée sans réponse et la place est en jeu) : ton plus ferme sans être
  agressif, mention d'autres familles en attente, date limite explicite, conséquence claire (libérer le
  créneau), porte de sortie (« dis-moi si certains documents te bloquent »). Écrire la date de relance et la
  date limite dans `Prochaine action`.
- **Échéance explicite** : vérifier à la date limite, pas avant. Pas de notification avant l'échéance. À
  l'échéance : réponse reçue, résumé et conseil ; silence, escalade proposée. Rien ne part sans l'accord explicite « envoie ».
- **Un fil sans réponse n'est pas un brouillon non envoyé** : si le dernier message est un envoi sans réponse,
  c'est une relance qui s'impose, pas un premier envoi.
- Date limite pour des documents : la donner comme un délai indicatif, pas comme une injonction.

## Désistement, réserves, incidents de RDV

- **Désistement** : une phrase de compréhension, aucune rétention. Remercier, tourner vers l'avenir.
  Fiche : `Etat` = Désisté (pas Non retenu), `Motif clôture` résumé, `Date de sortie`, `Prochaine action` avec date, bloc daté dans
  `Notes famille`, `Adaptation souhaitée` effacée. Fil archivé dans `{{gmail.libelle_refus}}`. Registre calé sur le fil. Détail : `references/desistement-famille.md`.
- **Famille avec réserves de fond** (permanences, engagement parental) : valoriser ses questions, laisser du temps
  sans date butoir, laisser une porte de sortie élégante, ton chaleureux, ne pas débattre du modèle. Le RDV 2
  permet de se projeter.
- **Perte de connexion pendant le RDV 1** : rassurer en une phrase, vérifier ce qu'elle a pu suivre. Si elle
  confirme son intérêt, passer au RDV 2 sans refaire un RDV 1. Si elle a manqué l'essentiel : récap écrit et
  prochain créneau. Répondre dans le même fil.
- **Famille pas disponible au créneau** : ne pas insister, ne pas inventer de date de remplacement, promettre un
  retour quand une session est fixée. `Retour RDV` reste En attente. Si le créneau refusé est une visio collective,
  ne pas fixer soi-même la date de substitution : livrer le brouillon et la phrase de remplacement prête à coller
  (`references/famille-pas-dispo-creneau.md`).
- **Observation supplémentaire avant confirmation** (RDV 2 bis) : `references/rdv2bis-observation-equipe.md`.
- **No Go après RDV 3** : mail de non-retenue bienveillant (remerciements, rappel de l'engagement qu'exige une
  {{creche.type}}, orientation vers des structures validées par l'équipe, disponibilité d'un membre de l'équipe
  pour en parler). Ne citer que des structures validées par l'équipe.

## Effectifs, trésorerie, collectivité

- **Effectif prévisionnel** : l'Airtable est la source unique. Séparer (1) adaptations validées (`Etat` = Validé et
  date d'adaptation renseignée) et (2) entrées potentielles (RDV 2 ou RDV 3, préciser ce qui manque). Retirer les
  départs annoncés (`Etat` = Intégré avec `Date de sortie`) avant de compter. Voir
  `references/effectif-previsionnel.md`, `references/effectif-petits-grands.md` (définition de petit et de grand).
- **Tableau des effectifs et fiche contacts** (un seul document) : `references/tableau-effectifs.md`. Pastilles de statut des tableaux : 🟢🔵🟡🟠⚪❌.
- **Adaptations** : lister toutes les familles avec une date d'adaptation, tous états confondus. Présenter en
  tableau (enfant, date, dossier reçu, notes). Quand une famille demande une autre date, expliquer le créneau
  proposé en citant les adaptations déjà calées. Adaptation : deux semaines calendaires, progression détaillée
  dans `references/post-rdv3-traitement.md`.
- **Récap trésorerie** : ne présenter comme « à venir » que les familles pas encore accueillies
  (`references/recap-tresorerie-promo-courante.md`). Mails trésorerie en Cc et vérification des envois :
  `references/mails-tresorerie-et-verification-envois.md`.
- **Commission d'attribution** ({{collectivite.nom}}, {{collectivite.email_commission}}) :
  `references/commission-creches-mairie.md`.
- **Diffusion d'un document à plusieurs familles** : `references/mails-diffusion-familles.md`.
- **Nettoyage du pipeline** : tableau fiche par fiche soumis à validation avant toute écriture
  (`references/nettoyage-pipeline-airtable.md`, `references/audit-cleaning-pipeline.md`).

## Style des mails

Le registre avec les familles est : **{{style.adresse_familles}}**. Il se cale sur le dernier message de la personne
responsable dans le fil, et peut évoluer vers le tutoiement après un RDV 2 réussi ou sur demande explicite. Un fil
déjà tutoyé reste tutoyé même si la famille repasse au vouvoiement. Un fil en anglais se rédige à 100 % en
anglais, un fil en français à 100 % en français, sans mélange.

Signature de tous les mails aux familles :

```
{{responsable.signature}}
```

Checklist avant de présenter un brouillon (à relire à chaque fois, aucun écart toléré) :

1. **Aucun tiret cadratin ni demi-cadratin.** Les chercher dans le texte. Virgule, deux-points, parenthèses ou
   point à la place.
2. **Accents français** corrects partout (é, è, ê, ô, ï, ü, ç, à, ù), même dans un mail informel.
3. **Signature** conforme au fil.
4. **Registre** (tutoiement ou vouvoiement) conforme au fil.
5. **Court** : 3-4 phrases une fois le contexte posé. Pas de blabla d'introduction.
6. **Pas de listes à puces** dans le corps, sauf les consignes pratiques du mail de confirmation du RDV 2 si le
   modèle les contient.
7. **Pas de formules commerciales** (« n'hésitez pas », « je reste à disposition », « Cordialement »), pas de
   transitions artificielles (« En outre », « Par ailleurs »).
8. **Pas d'emoji**, pas de points d'exclamation sauf enthousiasme sincère et rare (le mail d'annonce du RDV 3 peut
   en porter un dans la première phrase).
9. **Fiche vérifiée** : champs manquants greffés dans le mail (garde-fou 5).
10. **Excuses** : une phrase factuelle, jamais répétée, jamais une justification. Ne s'excuser d'un changement de
    date que si la date venait de la crèche.
11. **Ne pas commenter la situation personnelle** d'une famille pour justifier une décision : donner les faits
    (créneaux disponibles) et demander si cela convient.
12. **Mots à éviter** : la crèche n'est pas un « séjour » (écrire « la fin de la présence de [Enfant] à la crèche »).
13. **Gras** : seulement dans un mail HTML (partie texte brut obligatoire en plus), jamais d'astérisques dans un
    texte brut (`references/gmail-api-send.md`).

Test de vraisemblance avant de soumettre : « La personne responsable écrirait-elle vraiment ça, ou est-ce trop
parfait ? » Trop de transitions : couper. Trop poli : raccourcir. Trop explicatif : enlever la moitié des mots.
Ne pas singer une écriture « depuis un téléphone » : les accents restent. Exemples de voix et de formules :
`references/exemples-ton.md`.

**Mails internes** (trésorerie, vice-trésorerie, secrétariat, direction) : salutation « Hello », fermeture
« A plus », ton direct entre collègues, faits tirés d'Airtable. Le secrétariat est {{emails.secretariat}}, la
trésorerie {{emails.tresorerie}}.

## Menu de la semaine

Les brouillons `nouvelle_demande` (premier contact) et `reponse_rdv1` (réponse après un RDV 1) joignent le menu
de la semaine. Chercher dans Gmail le dernier mail de {{emails.cuisine}} avec la pièce jointe PDF
(libellé `{{gmail.libelle_menus}}` ou recherche `menu semaine has:attachment`). Le joindre au brouillon. S'il
n'y en a pas, continuer et écrire « Menu semaine non trouvé » dans le résumé. Ne jamais bloquer le workflow sur
cette pièce.

## Libellés Gmail

Libellé général : `{{gmail.libelle_recrutement}}`. Familles actives (RDV 1 fait ou plus) :
`{{gmail.libelle_candidats}}`. Un prospect sans RDV 1 garde le seul libellé général. Familles désistées ou non retenues : `{{gmail.libelle_refus}}`. Événements :
`{{gmail.libelle_evenements}}`. Quand une famille devient active, ajouter le libellé des candidats sans retirer
le libellé général. Détail : `references/labels-gmail.md`.

## Rapport de traitement des mails

Livrer un résultat structuré : urgences d'abord, messages à traiter (avec la famille nommée selon le garde-fou 8
et l'action proposée), tableau du pipeline actif (famille, état, prochaine action, à qui la main), brouillons
créés et validations attendues, relances à décider, incohérences de fiche trouvées. Ne marquer comme lu qu'après
traitement. Lire le message entier, pas l'aperçu.

## Index des références

Lire un fichier uniquement quand la tâche le demande.

| Fichier | Quand le lire |
|---|---|
| `references/airtable-schema.md` | Schéma de la base, formules de filtre, règles de saisie, modèles à créer |
| `references/airtable-rest-api.md` | Pièges Airtable valables pour tout connecteur (journaux, doublons, types de champs) et accès direct par API |
| `references/audit-cleaning-pipeline.md` | Audit du stock avant RDV 1 et des abandons |
| `references/calendar-integration.md` | Créer et vérifier les événements de RDV dans l'agenda |
| `references/calendrier-creche.md` | Fermetures, périodes et contraintes de calendrier de la crèche |
| `references/checklist-dossier.md` | Liste des pièces du dossier d'inscription |
| `references/commission-creches-mairie.md` | Commission d'attribution des places |
| `references/contraintes-vice-tresorerie.md` | Process trésorerie, participations, ce qui déclenche une mise à jour |
| `references/desistement-famille.md` | Une famille renonce, y compris le jour du RDV |
| `references/drive-folders.md` | Où se trouvent dossiers, modèles et documents dans Drive |
| `references/effectif-petits-grands.md` | Compter petits et grands |
| `references/effectif-previsionnel.md` | Effectif prévisionnel d'une promo |
| `references/envoi-programme-et-relance-finale.md` | Envoi différé et relance finale |
| `references/etat-completude-dossiers.md` | Point sur les dossiers des familles Validé |
| `references/exemples-ton.md` | Calibrer la voix des mails |
| `references/famille-pas-dispo-creneau.md` | Famille indisponible au créneau proposé |
| `references/fiche-famille-maj-post-rdv.md` | Mise à jour de la fiche après un RDV |
| `references/filoue-questionnaire.md` | Copier, partager et envoyer le questionnaire |
| `references/gmail-api-send.md` | Brouillons Gmail : bon fil, alias, destinataires, pièces jointes, format texte ou HTML |
| `references/gsheet-suivi-dossier.md` | Lire et mettre à jour la feuille de suivi d'un dossier |
| `references/labels-gmail.md` | Libellés Gmail et déplacements |
| `references/mails-diffusion-familles.md` | Premier contact et diffusion d'un document à plusieurs familles |
| `references/mails-tresorerie-et-verification-envois.md` | Copie trésorerie et contrôle des envois |
| `references/nettoyage-pipeline-airtable.md` | Nettoyage du pipeline, reclassement d'un dossier mort ou dormant |
| `references/nomenclature-familles.md` | Nommer les familles, ton interne, envoi à une date donnée |
| `references/ocr-phone-photos.md` | Photos de téléphone illisibles à l'OCR |
| `references/parsing-pieces-photographiees.md` | Pièces photographiées ou scannées |
| `references/patterns-analyse-dossier.md` | PDF vierge ou rempli : diagnostic |
| `references/pipeline-scan.md` | Scan complet du pipeline et des relances |
| `references/point-completude-dossiers.md` | Point de complétude : feuille, Drive, lecture des pièces |
| `references/post-rdv3-traitement.md` | Mails après RDV 3 (quatre décisions), adaptation |
| `references/rangement-pj-recues.md` | Ranger une pièce reçue et mettre les traces à jour |
| `references/rdv2bis-observation-equipe.md` | Observation avant confirmation |
| `references/recap-tresorerie-promo-courante.md` | Récap pour la vice-trésorerie |
| `references/relance-famille.md` | Relancer une famille dans le fil |
| `references/tableau-effectifs.md` | Tableau des effectifs et fiche contacts de l'année |
| `references/triage-inbox-general.md` | Scan complet des mails, libellé et boîte générale |
| `references/verification-dossier-pitfalls.md` | Pièges de la vérification de dossier |
| `references/verification-pieces-visuelle.md` | Lire une pièce que l'extraction de texte ne voit pas |
| `references/verifier-reponses-et-suivi-rdv1.md` | A-t-on répondu ? Audit du suivi du RDV 1 |


---

# Référence : recrutement-workflow/references/airtable-rest-api.md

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


---

# Référence : recrutement-workflow/references/airtable-schema.md

# Schéma Airtable : base de recrutement de {{creche.nom}}

Ce fichier décrit la base à créer (ou à reconnaître) pour que le plugin fonctionne. Une nouvelle crèche
recrée la base à l'identique : mêmes noms de tables, mêmes noms de champs, mêmes options. Les noms
comptent : le plugin désigne les champs par leur **nom exact**, accents et majuscules compris.

Base : `{{airtable.base_id}}`. Table des familles : `{{airtable.table_familles}}`. Table des modèles de mails :
`{{airtable.table_templates}}`.

Le plugin écrit seulement dans ces deux tables. Il n'a besoin que des droits de lecture et d'écriture sur les
enregistrements, plus la lecture du schéma (pour connaître les options des champs à choix).

## Table 1 : Familles

Une ligne = un enfant. Le champ titre est `Enfant`. Deux enfants d'une même fratrie ont deux lignes.

| Champ | Type Airtable | Options et notes |
|---|---|---|
| Enfant | Texte sur une ligne (champ titre) | Prénom de l'enfant. Enfant à naître : `À renseigner (Nom)` |
| Nom de famille | Texte sur une ligne | Si les parents ont deux noms : `Nom1 / Nom2` |
| Parent 1 | Texte sur une ligne | Nom complet, profession si connue |
| Parent 2 | Texte sur une ligne | Idem |
| Email Parent 1 | Email | Clé de recherche principale |
| Email Parent 2 | Email | |
| Tél Parent 1 | Numéro de téléphone | |
| Tél Parent 2 | Numéro de téléphone | |
| Adresse | Texte sur une ligne | Adresse postale de la famille |
| Date de naissance | Date | Format ISO `AAAA-MM-JJ` |
| Genre | Sélection unique | Fille, Garçon, Autre, Non renseigné |
| Tranche d’âge | Sélection unique | 0-1 an, 1-2 ans, 2-3 ans, 3 ans et +. Le nom contient une apostrophe typographique (’) : si vous recréez la base, gardez ce nom exact ou adaptez le skill |
| Catégorie | Sélection unique | Grand, Petit, Tout-petit |
| Année cible | Sélection multiple | Une option par promo : `AAAA-AAAA` (par exemple les 4 années autour de la promo en cours). Liste, jamais une chaîne |
| Source | Sélection unique | Bouche-à-oreille, Journée portes ouvertes, Contact direct, Parc / Voisinage, Retour famille, Alumni, plus les sources propres à la crèche (par exemple la collectivité) |
| Etat | Sélection unique | Prospect, RDV 1, RDV 2, RDV 3, Validé, En adaptation, Intégré, Alumni, Suspendu, Désisté, Non retenu |
| Date RDV 1 | Date | |
| Date RDV 2 | Date | |
| Date RDV 3 | Date | |
| Retour RDV 1 | Sélection unique | OK, En attente, Négatif |
| Retour RDV 2 | Sélection unique | OK, En attente, Négatif |
| Retour RDV 3 | Sélection unique | OK, En attente, Négatif |
| Adaptation souhaitée | Date | Premier jour d'adaptation voulu ou fixé |
| Mode de garde actuel | Texte sur une ligne | Nom de la structure ou « à domicile » |
| Prochaine action | Texte sur une ligne | Journal court : ce qui reste à faire et la trace des changements d'état |
| Motif clôture | Texte sur une ligne | Rempli pour Désisté et Non retenu |
| Notes famille | Texte multiligne | Historique et contexte, entrées datées |
| Date de sortie | Date | Départ d'un enfant intégré, ou clôture d'un dossier |
| Dossier Drive | URL | Dossier Drive de la famille |
| Suivi GSheet | URL | Feuille de suivi des pièces du dossier |
| Age (mois) | Formule | Lecture seule, voir ci-dessous |
| Age a l'adaptation (mois) | Formule | Lecture seule, voir ci-dessous |

### Formules

```
Age (mois)                 = IF({Date de naissance}, DATETIME_DIFF(TODAY(), {Date de naissance}, 'months'))
Age a l'adaptation (mois)  = IF(AND({Date de naissance}, {Adaptation souhaitée}),
                                DATETIME_DIFF({Adaptation souhaitée}, {Date de naissance}, 'months'))
```

Ces deux champs ne s'écrivent **jamais** : une écriture est refusée ou écrase la formule.

### Règles de saisie

- Les champs à choix (`Etat`, `Genre`, `Retour RDV X`, `Source`, `Catégorie`, `Tranche d’âge`) s'écrivent avec le
  **nom de l'option en clair** : `"Prospect"`. Le champ `Année cible` est une sélection multiple : `["AAAA-AAAA"]`.
- Il n'existe pas d'option `Abandonné`. Un abandon s'écrit `Etat` = `Désisté`, avec `Motif clôture` et `Date de sortie`.
- Une écriture sur un champ texte remplace tout le champ. Pour ajouter une entrée à `Notes famille` ou
  `Prochaine action` : lire la valeur actuelle, concaténer, écrire, puis relire pour vérifier.
- Les dates s'écrivent au format `AAAA-MM-JJ`.

## Table 2 : Templates Mails

Une ligne = un modèle de mail. Le plugin retrouve un modèle par son `Nom du template`.

| Champ | Type Airtable | Notes |
|---|---|---|
| Nom du template | Texte sur une ligne (champ titre) | Nom exact, voir la liste ci-dessous |
| Étape liée | Sélection unique | Prospect, RDV 1, RDV 2, RDV 3, Inscription |
| Objet | Texte sur une ligne | Objet du mail |
| Corps | Texte multiligne | Corps du mail avec ses variables |

Modèles à créer (noms standard utilisés à la création ; le plugin retrouve chaque modèle par la clé `modeles.*` des paramètres, qui peut porter un autre nom si la crèche avait déjà ses modèles) :

| Nom du template | Étape liée | Usage |
|---|---|---|
| Mail RDV 1 (premier contact) | Prospect | Présentation de la crèche, process en 3 étapes, demande d'informations |
| Confirmation RDV 1 | RDV 1 | Date, heure, lien de visio, documents joints |
| Mail réservation RDV 2 | RDV 2 | Envoi du lien de réservation du créneau d'observation |
| Confirmation RDV 2 | RDV 2 | Horaire, adresse, consignes pratiques |
| Confirmation RDV 3 | RDV 3 | Date, lien de visio, participants |
| Mail confirmation inscription | Inscription | Documents à fournir, modalités, planning |

Variables dans `Corps` : une variable s'écrit entre accolades, par exemple `{Parent 1}`, `{Enfant}`, `{Date RDV}`.
Le plugin les remplace par les données de la fiche et signale toute variable qu'il ne sait pas résoudre. Le
corps se termine par la signature `{{responsable.signature}}`.

## Vues conseillées (facultatif)

- Pipeline actif : `Etat` parmi Prospect, RDV 1, RDV 2, RDV 3, Validé, En adaptation, triée par `Prochaine action`.
- Adaptations à venir : `Adaptation souhaitée` non vide.
- Dossiers à compléter : `Etat` = Validé, `Suivi GSheet` non vide.

## Recherches (formules de filtre)

Ces formules marchent avec tout connecteur Airtable.

```
Par email          : OR({Email Parent 1}='x@example.com', {Email Parent 2}='x@example.com')
Par téléphone      : OR({Tél Parent 1}='+33600000000', {Tél Parent 2}='+33600000000')
Par prénom enfant  : SEARCH(LOWER('prenom'), LOWER({Enfant}))
Par nom de famille : SEARCH(LOWER('nom'), LOWER({Nom de famille}))
Avec date d'adaptation : NOT({Adaptation souhaitée} = '')
Pipeline actif     : OR({Etat}='Prospect', {Etat}='RDV 1', {Etat}='RDV 2', {Etat}='RDV 3')
```

Plusieurs fiches avec le même `Nom de famille` : fratrie possible, voir le skill.

## Création d'une fiche : champs minimaux

```json
{
  "Enfant": "Prénom de l'enfant",
  "Email Parent 1": "parent@example.com",
  "Etat": "Prospect",
  "Prochaine action": "RDV 1 à planifier"
}
```


---

# Référence : recrutement-workflow/references/audit-cleaning-pipeline.md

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


---

# Référence : recrutement-workflow/references/calendar-integration.md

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


---

# Référence : recrutement-workflow/references/calendrier-creche.md

# Contraintes calendrier de la crèche

Le calendrier annuel officiel de la crèche (fermetures, journées pédagogiques, assemblées) est envoyé aux parents en début d'année et déposé sur le Drive des parents. Le consulter chaque fois qu'une famille demande une date de fermeture, sans jamais la citer de mémoire.

## Fermeture estivale

La crèche est fermée pendant la période suivante : `{{creche.fermeture_estivale}}`. Aucun RDV 2 (observation) ni RDV 3 (visio de décision) ne peut avoir lieu pendant cette fermeture.

Impact sur le pipeline :
- Les familles qui cherchent une entrée à la rentrée ou juste après doivent faire leurs RDV 2 et 3 soit avant la fermeture, soit après la réouverture.
- Un RDV 3 juste avant la fermeture est une échéance clé pour les familles au calendrier serré.

## Adaptation

L'adaptation dure environ deux semaines, en douceur et de façon progressive. Elle est calée en fonction de l'arrivée des autres familles (`{{direction.prenom}}`, {{direction.fonction}}, communique le planning détaillé).

Règles qui en découlent :

- **Pas de démarrage le {{direction.jour_absence}}** : `{{direction.prenom}}` n'est pas présent ce jour-là et tient à assister aux observations.
- **On ne fait pas démarrer deux adaptations la même semaine**, et une adaptation ne doit pas chevaucher la fermeture des fêtes de fin d'année. Le dernier démarrage propre est celui qui laisse deux semaines complètes avant la fermeture ; sinon, c'est janvier après la réouverture.

## Fermeture des fêtes : l'échéance d'une entrée en janvier

Pour une entrée en janvier, la date d'adaptation et les pièces de trésorerie doivent être chez la vice-trésorerie (`{{emails.vice_tresorerie}}`) le **dernier jour ouvré avant la fermeture**, car son mandat de prélèvement se lance le {{tresorerie.jour_mandat}} du mois et ce jour tombe pendant la fermeture. À confirmer avec elle chaque année (délai de sa plateforme) et à inscrire dans le document de passation. Détail de la contrainte : `references/mails-tresorerie-et-verification-envois.md`.

## Créneaux RDV 2

Toujours {{rdv.horaire_observation}}, en semaine sauf le {{direction.jour_absence}}, à `{{creche.adresse}}`.

## Créneaux RDV 1 et RDV 3

En soirée, à partir de `{{rdv.horaire_visio}}`, en visio sur `{{rdv.lien_visio}}`. Durée : environ 1h à 1h30.

## Dates à connaître dans le calendrier annuel

À relever dans le calendrier de l'année en cours avant de proposer une date : rentrée, fermeture des fêtes (dates de fermeture et de réouverture), journées pédagogiques (crèche fermée), ponts, début de la fermeture d'été, assemblées générales, réunions pédagogiques, journées de grand ménage. Ne jamais proposer un RDV 2 ou une adaptation un jour de fermeture.


---

# Référence : recrutement-workflow/references/checklist-dossier.md

# Checklist dossier d'inscription

Source : le modèle du dossier d'inscription, dans le dossier Drive `{{drive.dossier_modeles_inscription}}` (versions modifiables dans `{{drive.dossier_modeles_modifiables}}`).

**Cette liste est une liste type.** Elle est à aligner sur les modèles du dossier `{{drive.dossier_modeles_inscription}}`, qui font foi : en cas d'écart, suivre les modèles et corriger la liste.

## Documents à remplir et signer

| # | Document | Vérification |
|---|----------|-------------|
| 1 | Convention d'entrée | Date + signature(s) parent(s) |
| 2 | Bulletin d'adhésion | Prénoms, noms, dates de naissance, téléphone, email, adresse, signature |
| 3 | Contrat d'accueil personnalisé | Prénom de l'enfant, dates, rythme, signature |
| 4 | Fiche de renseignements médicaux | Vaccins cochés + dates, groupe sanguin, allergies, médecin |
| 5 | Autorisation de donner du paracétamol | Case autorise ou n'autorise pas cochée, signature |
| 6 | Autorisation d'intervention médicale d'urgence | Cases transport + intervention, personnes autorisées |
| 7 | Fiche d'administration des médicaments | Texte d'information + signature |
| 8 | Autorisation de sortie | Case autorise, « lu et approuvé », signature |
| 9 | Liste des personnes autorisées | Prénom, nom, téléphone |
| 10 | Autorisation de droit à l'image | Cases album + réseaux cochées |
| 11 | Déclaration de remise des clés | Signée (rendue en fin d'adaptation) |

## Pièces supplémentaires

| # | Document | Pour | Format |
|---|----------|------|--------|
| 12 | Pages de vaccination du carnet de santé | Enfant | Photo ou scan |
| 13 | Extrait de casier judiciaire (bulletin n° 3) | Chaque parent | PDF vierge obligatoire |
| 14 | Attestation d'honorabilité | Chaque parent | PDF (valable 6 mois) |
| 15 | Certificat médical d'aptitude à la vie en collectivité | Enfant | PDF médecin daté |
| 16 | Certificat médical d'aptitude à garder des enfants | Chaque parent | PDF médecin daté |
| 17 | Avis d'imposition de l'année N-1 (revenus de l'année N-2) | Chaque parent ayant la charge de l'enfant, y compris un parent vivant à l'étranger si le couple n'est pas séparé | PDF, ou déclaration sur l'honneur des revenus N-2 si le parent n'a pas d'avis français |
| 18 | RIB compte courant | Famille | PDF ou image |
| 19 | Virement d'adhésion (`{{creche.montant_adhesion}}`) | Famille | Preuve de virement |
| 20 | Virement de garantie des clés (`{{creche.montant_garantie_cles}}`) | Famille | Preuve de virement |
| 21 | Données du questionnaire famille (enquête CAF) | Famille | Fichier tableur complété (copie de `{{drive.questionnaire_modele}}`) |

## À apporter à l'adaptation

- 4 photos de l'enfant, 10×15 cm (portrait)
- 4 photos d'identité de l'enfant

## Pièges fréquents lors de l'analyse

- **Un dossier peut être déclaré complet avec une page de vaccination manquante.** Ne pas figer de numéros de pages attendues dans la checklist : les carnets varient d'un enfant à l'autre. Le contrôle utile est de vérifier ce que le dossier contient réellement. Une fiche de renseignements médicaux cochée « vaccins à jour » est une déclaration de la famille, pas une page de carnet.
- **Certaines pages d'un carnet de santé ne portent aucun nom** : les pages intérieures ont les cases Nom, Prénom, Né(e) le laissées vides, l'identité n'est que sur la couverture. La pièce ne se rattache donc à l'enfant que par le mail et le dossier Drive. C'est l'usage courant : on ne demande rien à la famille pour cela. La relance des photos de vaccination au fil des mois revient à l'infirmière de la crèche, pas au recrutement.
- **Lire un carnet de santé en rendu image, jamais en reconnaissance de texte** : écriture manuscrite sur formulaire pré-imprimé.
- **Modèle vierge + photos** : certaines familles envoient le PDF du modèle non rempli et, à part, des photos des formulaires remplis. Vérifier si le PDF contient des champs remplis ou seulement le modèle. Les photos de basse résolution (1280 pixels ou moins) sont souvent illisibles : demander des scans ou le PDF rempli.
- **Casier judiciaire et avis d'imposition fusionnés** : le PDF téléchargé depuis le site du casier judiciaire peut contenir 3 pages : la page 1 est le bulletin n° 3, les pages 2 et 3 un avis d'imposition fusionné par erreur. Traiter les pages séparément.
- **Certificat médical douteux** : si la famille demande « est-ce le bon document ? », vérifier les mentions clés : « apte à être gardé en collectivité » (enfant) et « apte à garder des enfants » (parents).
- **Un PDF rempli en manuscrit** (couche image) peut sembler vierge si on n'en lit que le texte extractible. Toujours afficher les pages en image avant de conclure qu'un PDF est vide.


---

# Référence : recrutement-workflow/references/commission-creches-mairie.md

# Commission d'attribution des places en crèche (procédure récurrente)

Procédure applicable à chaque commission de la collectivité `{{collectivite.nom}}`.

## Le déclencheur

Un mail de la commission (`{{collectivite.email_commission}}`), objet du type `COMMISSION CRECHE <MOIS> <ANNÉE>`. Il y a au moins deux commissions par an, aux dates fixées par la collectivité. La collectivité demande la liste des enfants accueillis (parfois formulée « enfants inscrits » dans les relances) pour ne pas attribuer une place municipale à un enfant déjà accueilli en structure associative. Une demande qui reste sans réponse n'est pas relancée indéfiniment : ne pas laisser passer l'échéance.

## Le classeur

- Une feuille avec les colonnes `NOM` | `PRÉNOM` | `DATE DE NAISSANCE` : repérer la ligne d'en-tête du classeur et écrire sous elle, dans les lignes prévues. Vérifier à chaque envoi de la collectivité qu'il n'y a pas de protection ni d'onglet caché (la trame peut changer).
- Le fichier est **pré-titré au nom, à l'adresse et au téléphone de la structure**. Le laisser tel quel, ne modifier que les lignes.
- **Le renvoyer sous son nom d'origine**, pour que la collectivité le rapproche de son envoi.
- `NOM` en majuscules, `PRÉNOM` en casse normale avec accents, `DATE DE NAISSANCE` **en texte `JJ/MM/AAAA` avec format de cellule texte** : une vraie date de tableur s'afficherait selon la machine du destinataire (ISO ou format américain).
- Écrire sur une **copie du fichier d'origine** pour conserver styles, fusions, largeurs et hauteurs.

## Qui figure sur la liste

Source : table `{{airtable.table_familles}}` croisée avec la fiche contacts de l'année (`{{drive.fiche_contacts}}`).

- **Retenir** : `Intégré` et `En adaptation`, plus `Validé` quand l'entrée est imminente (voir l'arbitrage ci-dessous), avec `Année cible` = année en cours.
- **Écarter** : les `Intégré` dont `Année cible` ne couvre pas l'année en cours (partis à l'école maternelle), et **tous les `Suspendu`**, qui sont des candidatures en veille jamais entrées (le vérifier dans `Motif clôture`, pas seulement sur l'état).
- **La fiche contacts de l'année est un annuaire, pas un état des présents** : elle contient les familles dont l'entrée est décidée, y compris pour plus tard. Elle sert à recouper les noms de famille et les dates de naissance, pas à établir la liste.
- **Arbitrage retenu : un enfant dont l'adaptation vient de démarrer compte comme accueilli** et figure sur la liste. Une entrée prévue dans plusieurs mois ne figure pas.
- Doublons : la base peut porter deux fiches pour le même enfant (dont une vide). Compter une fois, et le signaler à la personne responsable.
- Contrôle de cohérence : comparer l'effectif total avec les `{{creche.capacite}}` places agréées.

## Envoi

- Le plugin prépare le **brouillon** et le présente ; il ne l'envoie qu'après « envoie » de la personne responsable (sinon elle l'envoie elle-même depuis Gmail).
- Répondre au message qui porte le classeur (l'envoi groupé), **en « répondre » simple, jamais à tous** : la collectivité met en clair dans le champ « À » de cet envoi les adresses de toutes les structures du territoire.
- Depuis l'alias `{{emails.recrutement}}`, pièce jointe = le classeur rempli. Corps court : ce que contient le tableau, le nombre d'enfants, et la question à poser si un cas n'est pas tranché par le courrier de la collectivité.
- Échéance ferme : une liste envoyée après la date limite n'est pas prise en compte. Si aucun accusé de réception n'est arrivé avant l'échéance, rappeler à la personne responsable de le vérifier.


---

# Référence : recrutement-workflow/references/contraintes-vice-tresorerie.md

# Trésorerie et participations familiales : process et contraintes

Règles de fonctionnement avec la vice-trésorerie et la trésorerie. Chercher leurs échanges par alias (`{{emails.vice_tresorerie}}`, `{{emails.tresorerie}}`), jamais par prénom ; une recherche sur l'expéditeur `tresorerie` retrouve aussi `vice-tresorerie`.

## Deux fonctions

- **Vice-trésorerie** (`{{emails.vice_tresorerie}}`) : calcule le taux horaire de chaque enfant, lance le mandat de prélèvement, tient un Drive avec un fichier par enfant, interroge la CAF sur les cas fiscaux.
- **Trésorerie** (`{{emails.tresorerie}}`) : tient les comptes bancaires, donc voit les virements d'adhésion et de garantie.
- **Qui confirme les virements n'est pas fixé** : l'une ou l'autre peut le faire. **Dans le doute, mettre les deux alias en copie l'un de l'autre** sur tout échange portant sur les virements (adhésion `{{creche.montant_adhesion}}`, garantie `{{creche.montant_garantie_cles}}`), plutôt que de choisir un destinataire.

## Ce que le recrutement transmet, quand, par quel canal

Pour tout nouvel enfant : **les avis d'imposition des parents, leur RIB, le premier jour d'adaptation**, et **tout changement de cette date** (elle influe sur la facturation). Canal : **mail à `{{emails.vice_tresorerie}}`, dès que c'est confirmé** ; le règlement prévoit l'envoi des documents à cette adresse.

- Délai : communiquer la date d'adaptation un à deux mois à l'avance.
- La vice-trésorerie n'utilise pas Airtable et ne consulte pas le Drive du recrutement sans notification. Ne pas compter sur la consultation des outils : envoyer un mail.
- Les familles envoient souvent leurs pièces directement à la vice-trésorerie ou à la trésorerie. Ces pièces n'arrivent pas dans le Drive du recrutement.

## Calendrier

- Le mandat est lancé **le {{tresorerie.jour_mandat}} du mois** sur la plateforme de prélèvement, et la facturation commence **au point de départ fixé par le règlement : {{tresorerie.debut_facturation}}**. Une date apprise après le {{tresorerie.jour_mandat}} décale le prélèvement : la communiquer à temps.
- Entrée en janvier : le {{tresorerie.jour_mandat}} décembre tombe pendant la fermeture. Confirmer chaque année la date limite avec la vice-trésorerie et l'écrire dans le document de passation (voir `references/calendrier-creche.md`).

## Règles fiscales tranchées

- **Millésime** : le taux de l'année N se calcule sur les revenus N-2, donc l'avis d'imposition établi en N-1. La vice-trésorerie relance chaque année toutes les familles pour le nouvel avis et l'adhésion.
- **Un avis par parent ayant la charge de l'enfant**, pas un par foyer fiscal.
- **Couple non séparé, un parent vivant ailleurs, y compris à l'étranger : les ressources des deux parents comptent** (position de la CAF, relayée par la vice-trésorerie). Sans avis français : déclaration sur l'honneur des revenus N-2. Seul un couple séparé, avec un parent qui assume seul la charge, relève de la monoparentalité.
- Conséquence : demander au dossier si les parents sont séparés ou si le second parent est seulement éloigné, et le dire à la vice-trésorerie.
- Changement de situation (perte de revenus, séparation, nouvel enfant) : révision possible, appréciée par la vice-trésorerie. Le recrutement cite la clause et route la demande (`references/mails-tresorerie-et-verification-envois.md`).

## Politique des virements

La règle « pas de virement avant le RDV 3 validé » est ferme : les virements sont autorisés seulement quand `Etat` = `Validé` (RDV 3 validé). Dans ce cas on ne dissuade pas la famille. Vérifier le statut dans la fiche avant de rédiger. Dans ce cas, noter dans la feuille de suivi que la réception du virement est à confirmer.

## Récapitulatif mensuel

Un point par mois à la vice-trésorerie (trésorerie en copie) : adaptations des 60 prochains jours et pièces de trésorerie encore ouvertes. **S'il n'y a rien à signaler, le point dit simplement « RAS »** : ne pas sauter le mois sans rien écrire. Périmètre du point : `references/recap-tresorerie-promo-courante.md`. La vice-trésorerie veut un mail par enfant au fil de l'eau, pas un tableau.

## Pièges

- **Statut tenu de mémoire** : avant d'affirmer qu'une pièce manque, vérifier dans les mails. Une famille a pu l'envoyer directement à la vice-trésorerie.
- **Objet pollué** : les groupes de discussion ajoutent un préfixe à l'objet des mails. Ne pas le reprendre dans les réponses.
- **Message lisible seulement en citation** : un message ancien peut n'apparaître que cité dans la réponse suivante. Lire les citations avant de dire qu'un échange n'existe pas.
- **Attribution** : vérifier qui a écrit quoi dans un fil avant de prêter une position à la vice-trésorerie ou à un ancien responsable du recrutement.
- **Base pas à jour** : une fiche Airtable peut être en retard sur la réalité (état, dates). Corriger la fiche et le signaler dans le point suivant.


---

# Référence : recrutement-workflow/references/desistement-famille.md

# Désistement d'une famille en cours de recrutement

Procédure quand une famille annonce qu'elle arrête le processus (avant ou après un RDV, y compris le jour même du rendez-vous). Le plugin rédige la réponse, la présente et crée le brouillon ; la personne responsable valide et dit « envoie ».

## 1. Réponse à la famille

Courte, 3 à 4 phrases, registre calqué sur le fil, signature du fil (`{{responsable.signature}}` par défaut). Prise d'acte simple, aucun détail interne, aucune relance, aucune formule commerciale. Le rendez-vous à venir est explicitement annulé dans la phrase de prise d'acte, sinon la famille peut douter qu'il soit bien annulé.

**Toujours demander deux choses, même si la réponse est un non définitif.** La personne responsable s'en sert pour situer la crèche face aux autres modes de garde et pour faire le retour aux professionnelles :

- vers quel mode de garde la famille s'oriente ;
- ce qui a guidé son choix.

Les poser comme une ouverture, jamais comme une condition ni comme un préalable au désistement : « Si vous avez un moment, j'aimerais savoir… cela nous aide à comprendre comment nous nous positionnons et à en faire le retour à l'équipe. » Une formulation qui laisse la famille libre d'ignorer la question.

## 2. Avant d'écrire : vérifier l'étape réelle du pipeline

Lire `Date RDV 1/2/3` et `Retour RDV 1/2/3` sur la fiche, jamais le numéro de RDV annoncé dans le fil : une fiche restée en `Etat` = `RDV 2` peut correspondre à un RDV 2 déjà tenu et à un RDV 3 programmé. Une erreur d'étape se propage dans le mail et dans les actions Airtable.

Si le rendez-vous annulé a lieu le jour même, l'annulation auprès des professionnelles (souvent joignables hors Gmail) ne passe pas par ce mail : le signaler à la personne responsable, qui la gère souvent elle-même.

## 3. Fiche Airtable

Champs à mettre à jour, en lecture puis écriture (relire la valeur complète avant chaque écriture, relire après, voir `references/airtable-rest-api.md`) :

- `Etat` = `Désisté`.
- `Motif clôture` = motif rapporté par la famille, avec la date, en une phrase.
- `Date de sortie` = date du désistement.
- `Date RDV N` du dernier rendez-vous réellement tenu, si le champ est vide alors que le RDV a eu lieu.
- `Retour RDV N` : ne le remplir que si un retour existe (famille ou équipe). Le retour de la famille seul ne vaut pas retour d'équipe : à arbitrer avec la personne responsable.
- `Notes famille` : journal daté, ajouté en fin de valeur avec un retour à la ligne.
- `Prochaine action` : ajout en fin de valeur séparé par ` | ` (champ texte sur une ligne, les retours à la ligne sont aplatis).

## 4. Rangement Gmail : tout le dossier familial

Une famille = plusieurs fils (demande initiale, confirmations, fil du RDV). Construire la liste des messages depuis **tous** les fils, reçus **et** envoyés, y compris les fils séparés (par exemple un échange avec la trésorerie) et le dernier message envoyé.

- Appliquer à tous ces messages le libellé `{{gmail.libelle_refus}}` (fil clos, jamais `{{gmail.libelle_candidats}}`) et garder `{{gmail.libelle_recrutement}}`, les sortir de la boîte de réception et les marquer lus.
- Ne pas retirer le libellé parent `{{gmail.libelle_recrutement}}` quand on ajoute le sous-libellé.
- Si la personne nomme elle-même la destination (par exemple « déplace tout dans le dossier candidats »), la suivre : ne pas ajouter `{{gmail.libelle_refus}}` de sa propre initiative, le proposer en une ligne à la fin.

## 5. Relecture obligatoire

Relire chaque message un par un et compter les exceptions : aucun message ne doit rester dans la boîte de réception ou non lu, et tous doivent porter le libellé cible. Un comptage global par libellé ne prouve pas le rangement d'un fil. Puis relire la fiche Airtable pour afficher `Etat`, les dates et la fin des journaux.


---

# Référence : recrutement-workflow/references/drive-folders.md

# Dossiers Drive du recrutement

## Dossiers racine (dans le Drive partagé)

| Dossier | Clé | Usage |
|---------|-----|-------|
| Dossiers nouvelles familles | `{{drive.dossier_familles}}` | Dossiers individuels des familles (un sous-dossier par promo, puis un dossier par enfant) |
| Modèles du dossier d'inscription | `{{drive.dossier_modeles_inscription}}` | Modèles et documents du dossier d'inscription à envoyer aux familles |
| Versions modifiables | `{{drive.dossier_modeles_modifiables}}` | Sous-dossier des modèles éditables, sources des documents à remplir |

Autres documents de référence : dépliant de présentation (`{{drive.depliant}}`), projet pédagogique (`{{drive.projet_pedagogique}}`), questionnaire modèle (`{{drive.questionnaire_modele}}`), feuille de suivi des dossiers (`{{drive.suivi_dossiers}}`).

## Nommage et recherche

- Le dossier d'une famille est créé au nom `Prénom NOM` de l'enfant (par exemple « Léo DURAND »), pas au nom de famille seul, sous le dossier `Promo AAAA-AAAA` concerné. Les pièces rangées dedans suivent `TYPE - Titulaire - AAAA-MM-JJ.ext` (`references/verification-pieces-visuelle.md`).
- La liste des dossiers évolue à chaque famille validée : **toujours lister le contenu réel du dossier parent** avant de chercher un dossier de famille, et recouper avec le champ `Dossier Drive` de la fiche Airtable. Ne jamais se fier à une liste mémorisée.

## Document vierge reçu d'un tiers

Quand un professionnel ou le secrétariat envoie un formulaire vierge à jour (remplaçant des documents plus anciens), il se range dans le dossier des modèles du dossier d'inscription (`{{drive.dossier_modeles_inscription}}`), et non dans les versions modifiables (ce sont les sources éditables).

- Nommer le fichier `TYPE - formulaire vierge - AAAA-MM-JJ.pdf` (date du jour de réception), pas le nom brut de la pièce jointe.
- Après le dépôt, **relister le dossier** pour confirmer le rangement avant de l'annoncer : la réponse d'une création de fichier ne montre pas toujours le dossier parent.

## Partage des documents envoyés aux familles

Tout fichier envoyé à une famille par lien Drive doit être partagé en **« Toute personne disposant du lien », lecteur**. Sans ce partage, la famille tombe sur l'écran « Un accès vous a été demandé » et écrit pour demander pourquoi.

- Fichiers concernés : le dépliant (`{{drive.depliant}}`) et le projet pédagogique (`{{drive.projet_pedagogique}}`), qui n'ont souvent que des permissions nominatives.
- Avant d'envoyer le lien, vérifier les permissions du fichier : s'il n'y a pas d'accès « toute personne disposant du lien », l'ajouter (lecteur).
- Quand une famille signale un accès refusé sur un document de recrutement, c'est ce réglage (pas un souci de droit de la famille) : corriger le partage, répondre « réglage du fichier corrigé, réessayez le même lien ».


---

# Référence : recrutement-workflow/references/effectif-petits-grands.md

# Effectif présent : combien de petits, combien de grands

Définition métier : « petit » = enfant qui **n'est pas en dernière année de crèche** ; « grand » = enfant en dernière année, qui part à l'école en septembre suivant. Ce n'est pas la catégorie d'âge de la crèche, c'est le critère de **roulement** : c'est lui qui dit combien de places se libèrent et combien d'enfants il faut recruter pour la rentrée suivante.

## Critère objectif

Un enfant né en N entre à l'école maternelle en septembre N+3. Il est donc **en dernière année de crèche pendant l'année scolaire (N+2)-(N+3)**. Pour l'année scolaire AAAA-(AAAA+1), les grands sont les enfants nés en AAAA-2, quel que soit le mois de naissance (un enfant né en novembre entre à l'école comme les autres, en septembre).

## Requête et filtres

Dans la table `{{airtable.table_familles}}` :

1. Filtre : `OR({Etat}='Intégré',{Etat}='En adaptation')`. Ce sont les seuls états qui comptent dans l'effectif physique.
2. **Exclure les fiches dont `Année cible` ne contient pas l'année en cours** : ce sont des enfants partis que personne n'a basculés en `Alumni`.
3. **Dédupliquer** : un même enfant peut avoir deux fiches dont une sans date de naissance. Garder la fiche datée, sinon le compte double.
4. Calculer petits et grands à partir de `Date de naissance`. Ne pas se servir du champ `Catégorie`.

## Le champ `Catégorie` n'est pas pilotable en l'état

Le champ n'est pas recalé au changement d'année scolaire : des enfants déjà partis y portent `Grand` et des enfants réellement en dernière année y portent encore `Petit`. Recalculer par date de naissance. Si la personne veut s'en servir, lui proposer le recalage (liste des fiches à basculer) au lieu de le faire d'office.

## Pièges de comptage

- **Les `Suspendu` ne comptent pas** dans l'effectif présent : ils gardent une trace du dossier, pas une place occupée.
- **Un `Validé` n'est pas encore entré** : ne pas le compter comme présent, même si l'entrée est proche.
- **`Année cible` incomplète** : un enfant `Intégré` qui n'a que l'année précédente est peut-être encore là. Compté comme sorti, il fausse le nombre de grands. Signaler l'ambiguïté, ne pas trancher.
- Contrôle de cohérence : l'effectif présent recoupe le chiffre transmis à la collectivité (`references/commission-creches-mairie.md`) ; si un nouveau calcul s'en écarte, c'est un filtre qui a bougé, pas la crèche.

## Ce que l'équilibre implique pour une admission

À la rentrée suivante, tous les grands partent. Nombre d'entrées nécessaires = `{{creche.capacite}}` places moins (effectif présent moins grands). Exemple fictif : 20 places, 17 présents dont 9 grands, il reste 8 enfants, il faut environ 12 entrées. D'où la question posée à chaque nouvelle famille :

- un enfant qui sera grand à la prochaine rentrée et qui entre en cours d'année n'occupe une place que **dix mois** environ et ne construit pas l'équilibre suivant ;
- un enfant né un an ou plus après les grands reste deux ou trois ans et sert le roulement ;
- un enfant déjà grand pour la rentrée suivante (par exemple 14 mois en octobre, donc 25 mois en septembre suivant) entre lui aussi pour une seule année, même s'il était « petit » au moment du premier contact.

Arbitrage type à remettre à la personne responsable : prendre un grand maintenant remplit une place tout de suite mais réduit la marge de l'année suivante ; attendre privilégie la durée mais risque de perdre la famille. Cet arbitrage est le sien, éventuellement éclairé par l'avis de `{{direction.prenom}}` ({{direction.fonction}}). Si elle le demande, préparer pour `{{direction.prenom}}` un brouillon court : objet « Recrutement : une place pour dix mois, ou attendre la rentrée prochaine ? », les chiffres en tête, les deux branches en puces, une question ouverte, signature `{{responsable.signature}}`.


---

# Référence : recrutement-workflow/references/effectif-previsionnel.md

# Effectif prévisionnel d'une promo

Pattern de synthèse des effectifs par cohorte. Déclencheur : « état prévisionnel des effectifs de la promo AAAA-AAAA ».

## Étapes

1. Lire le schéma de la table `{{airtable.table_familles}}` pour connaître les options de `Année cible`.
2. Lister toutes les familles de la base avec les champs : `Enfant`, `Nom de famille`, `Etat`, `Année cible`, `Adaptation souhaitée`, `Tranche d’âge`.
3. Filtrer pour ne garder que les familles dont `Année cible` contient la promo cible.
4. Catégoriser par `Etat`.

## Catégories et code couleur

| Couleur | Catégorie | Critère |
|---------|-----------|---------|
| 🟢 | Déjà en place | Intégré + En adaptation |
| 🔵 | Entrants confirmés | Validé |
| 🟡 | En bonne voie | RDV 3 |
| 🟠 | Plus éloigné | RDV 2, RDV 1 |
| ⚪ | Prospects | Prospect |
| ❌ | Désistements | Désisté, Non retenu |

## Présentation

- Une section par catégorie avec la liste : `<prénom enfant> (parent1/parent2)` + date d'adaptation si disponible.
- Sous-section « Continuent depuis la promo précédente » pour les `Intégré` qui ont aussi l'année précédente.
- Tableau synthétique final : Catégorie | Effectif cumulé.
- Toujours inclure les désistements de la même promo (utile pour le ratio de conversion).

## Pièges

- Une famille peut avoir plusieurs promos (la précédente et la promo cible) : vérifier que la promo cible est bien présente.
- Un filtre « contient au moins une des valeurs » sur un champ à choix multiple attend une liste, pas un texte seul.
- Ne pas oublier les `Intégré` qui continuent : ce sont des enfants déjà présents.
- Vérifier les doublons de prénoms (deux enfants du même prénom) : la nomenclature `<prénom enfant> (parent1/parent2)` les distingue.


---

# Référence : recrutement-workflow/references/envoi-programme-et-relance-finale.md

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


---

# Référence : recrutement-workflow/references/etat-completude-dossiers.md

# État de complétude des dossiers (traitement par lot)

Workflow pour la demande récurrente : « point sur les candidatures validées », « état de complétude des dossiers ».

## Étapes

1. **Lister les familles `Validé`** dans Airtable (règles d'accès : `references/airtable-rest-api.md`). Champs à relever : `Enfant`, `Nom de famille`, `Etat`, `Dossier Drive`, `Suivi GSheet`, `Adaptation souhaitée`, `Prochaine action`. Une adaptation proche = priorité de relance.

2. **Lire la feuille de suivi de chaque famille** (lien dans `Suivi GSheet`, modèle de la feuille : `{{drive.suivi_dossiers}}`). Structure type : catégories A (dossier rempli), B (pièces supplémentaires : vaccins, casiers, attestations, certificats médicaux), C (vice-trésorerie : avis d'imposition, RIB, virements, questionnaire famille), D (à l'adaptation : photos, fonctions). Statuts ✅ / 🔴 / ⏳.

3. **Recouper avec le contenu réel du dossier Drive de la famille** (la feuille peut être obsolète ou incomplète) : lister les fichiers du dossier. Un fichier présent dans Drive mais non marqué dans la feuille = mise à jour à faire. Un manque confirmé = relance.

4. **Vérifier l'historique des pièces jointes dans Gmail** pour confirmer que rien n'a été envoyé sans être archivé : rechercher tous les mails de la famille (expéditeurs : les adresses des deux parents), puis ceux qui portent une pièce jointe, et regarder la fenêtre postérieure à la dernière relance. La liste des mails avec pièce jointe révèle immédiatement si des pièces sont passées. Avant d'affirmer qu'une famille n'a rien envoyé, le prouver ainsi, sans oublier les pièces envoyées directement à la vice-trésorerie ou à la trésorerie.

## Livrable

Un état par famille : ✅ / 🟡 / 🔴 avec le décompte par catégorie (A/B/C/D), l'adaptation souhaitée, et l'action recommandée (relance, rien, vérifier). Signaler les familles sans dossier Drive (normal pour une entrée dans plusieurs mois).


---

# Référence : recrutement-workflow/references/exemples-ton.md

# Guide de ton pour les mails aux familles

Registre avec les familles : `{{style.adresse_familles}}`. Signature : `{{responsable.signature}}`.

Les exemples ci-dessous sont **fictifs** et écrits au vouvoiement. Si le registre est le tutoiement, transposer (vous, votre, vos deviennent tu, ton, tes) sans changer la structure. Dans un fil déjà engagé, le registre du fil prime. Les exemples servent à calibrer le ton des brouillons : ne jamais les recopier mot pour mot.

---

## Exemple 1 : proposer un RDV 1 après un long silence

```
Bonjour Julie, bonjour Marc,

Toutes mes excuses pour ce long silence. Je vous avais dit que je vous
ajoutais à la liste du prochain RDV 1 et je n'ai pas donné suite.

Je propose de faire le RDV 1 ce vendredi, à {{rdv.horaire_visio}}, en visio :
{{rdv.lien_visio}}

Est-ce que ce créneau vous conviendrait ?

Merci de me confirmer,
{{responsable.signature}}
```

**Structure** : excuse factuelle, constat du manquement, proposition, question fermée. Signature courte.

---

## Exemple 2 : proposer un RDV 1 (remplacement d'un créneau annulé)

```
Bonjour Sarah, bonjour Tom,

Je reviens vers vous comme promis pour vous proposer une nouvelle date
de RDV 1. Merci encore pour votre patience et votre compréhension après
l'annulation.

Je propose vendredi, à {{rdv.horaire_visio}}, en visio :
{{rdv.lien_visio}}

Est-ce que ce créneau vous irait ?

À bientôt,
{{responsable.signature}}
```

**Structure** : « Je reviens vers vous comme promis » (on tient un engagement), proposition, question fermée.

---

## Exemple 3 : répondre à une indisponibilité

```
Bonjour Aïcha,

Pas de souci, je comprends tout à fait. Je note la situation.

Je n'ai pas encore de prochaine session de RDV 1 de prévue, mais je reviens
vers vous dès que j'en programme une.

Bien à vous,
{{responsable.signature}}
```

**Structure** : accueil bienveillant, constat, promesse de suivi. Pas d'excuse, pas de justification. Voir aussi `references/famille-pas-dispo-creneau.md` : on ne promet ni date ni créneau individuel.

---

## Exemple 4 : corriger une erreur (RDV 2)

```
Bonjour Emma, bonjour Hugo,

Petite correction sur le créneau du RDV 2 : c'est bien de
{{rdv.horaire_observation}}. Toutes mes excuses pour cette erreur dans mon
précédent message.

On se retrouve donc le jeudi, de {{rdv.horaire_observation}}, à {{creche.adresse}}.

Bien à vous,
{{responsable.signature}}
```

**Structure** : correction directe, excuse en une phrase, confirmation du bon créneau.

---

## Exemple 5 : confirmation du RDV 1 et demande d'informations (premier contact complet)

```
Bonjour Julie, bonjour Marc,

Merci pour votre message et pour vos coordonnées.

On se retrouve donc ce vendredi, à {{rdv.horaire_visio}}, pour une visio avec d'autres
familles, sur ce lien :
{{rdv.lien_visio}}

D'ici à la visio, je vous envoie le projet pédagogique de la crèche, ainsi
qu'un menu de la semaine pour la curiosité.

Pour compléter votre fiche, pourriez-vous me préciser par retour de mail la
date de naissance exacte d'Inès, vos professions respectives, votre adresse
postale et le nom de votre mode de garde actuel ?

Bien à vous,
{{responsable.signature}}
```

**Structure** : confirmation, détails pratiques, documents joints, demande d'informations en une phrase. Plus long, car premier contact. Ne jamais envoyer un mail séparé pour un champ manquant : la demande s'intègre au mail en cours.

---

## Exemple 6 : relance après annulation de notre côté (RDV 1)

```
Bonjour Aïcha, bonjour Karim,

Merci pour votre relance. Toutes mes excuses de vous avoir prévenus trop
tard pour ce soir, ce n'est pas idéal.

Je préfère reporter le RDV 1. Je propose vendredi, à {{rdv.horaire_visio}}, en visio :
{{rdv.lien_visio}}

Est-ce que cela vous conviendrait ?

Bien à vous,
{{responsable.signature}}
```

**Structure** : remercier de la relance, excuse factuelle (« ce n'est pas idéal »), nouvelle proposition, question.

---

## Exemple 7 : premier contact long (présentation d'une structure parentale)

```
Bonjour Sarah, bonjour Tom,

Merci pour votre message. Je m'appelle {{responsable.prenom}} et je suis
{{responsable.fonction}} à {{creche.nom}} ({{creche.type}}).

Un point important en préambule : dans notre structure, les parents
s'engagent. Au-delà de l'accueil d'Adam, cela suppose une participation
régulière à la vie de la crèche (permanences aux côtés des professionnels,
tâches administratives, décisions collectives). Il est utile de bien
mesurer cette disponibilité de votre côté.

Un accueil est envisageable sur le principe, sous réserve d'une place
disponible sur la tranche d'âge d'Adam, que je dois vérifier.

Le recrutement se déroule en trois étapes : une visio d'information, une
observation à la crèche avec Adam, puis une visio avec un membre de
l'équipe professionnelle.

Dites-moi si vous souhaitez avancer : je reviendrai alors vers vous sur la
disponibilité d'une place et sur une première date de rendez-vous.

Bien à vous,
{{responsable.signature}}
```

**Structure** : plus long (premier contact), point important en préambule, question ouverte à la fin. Exemple de structure à adapter, jamais à recopier.

---

## Exemple 8 : accusé de réception d'un dossier complet (ton plus enjoué)

```
Bonjour Aïcha, bonjour Karim,

Merci pour les certificats médicaux, tout est bien arrivé et vérifié. Et
merci pour le numéro de téléphone, j'ai complété votre fiche.

Votre dossier est maintenant complet de notre côté, il ne restera plus
que les photos d'identité à nous apporter le jour de l'adaptation.

On a hâte de vous accueillir, Lina va adorer la crèche.

À très vite à la crèche !
{{responsable.signature}}
```

**Structure** : dossier complet, reste mineur (photos à apporter), enthousiasme mesuré, clôture chaleureuse. Ce ton plus enjoué n'est utilisé que pour ce type d'accusé de réception, ou sur demande de la personne responsable.

---

## Exemple 9 : registre anglais chaleureux (famille anglophone)

```
Hi Julie,

Thank you for your message, and apologies for my late reply.

The next RDV 3 is scheduled on Thursday evening. Would that work for you?

Best,
{{responsable.signature}}
```

| Trait | Exemple |
|-------|---------|
| Salutation | `Hi [Name],` (pas de `Dear`) |
| Excuses | `My apologies`, une seule fois |
| Clôture | `Best` ou `See you soon` (pas de `Yours sincerely`) |
| Ponctuation | exclamations rares, points de suspension exceptionnels |

---

## Traits récurrents

| Trait | Exemple |
|-------|---------|
| Signature courte (le plus fréquent) | `{{responsable.signature}}` |
| Registre | `{{style.adresse_familles}}`, constant sur tout le fil |
| Question directe | `Est-ce que ce créneau vous conviendrait ?` |
| Formule d'excuse | `Toutes mes excuses pour cette erreur`, `ce n'est pas idéal` |
| Formule de promesse | `je reviens vers vous dès que j'en programme une` |
| Accents | toujours (voir `references/gmail-api-send.md` : une réponse sans accents est une faute) |
| Dates | jour et heure explicites, jamais « la semaine prochaine » seul |


---

# Référence : recrutement-workflow/references/famille-pas-dispo-creneau.md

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


---

# Référence : recrutement-workflow/references/fiche-famille-maj-post-rdv.md

# Tenir la fiche famille à jour après un rendez-vous

Déclencheur : un RDV (1, 2 ou 3) vient d'être fixé, déplacé ou tenu pour une famille, et une confirmation est partie (ou va partir). Table `{{airtable.table_familles}}`.

## Les champs qui bougent

| Champ | Valeur | Quand |
|---|---|---|
| `Date RDV 1` / `Date RDV 2` / `Date RDV 3` | `AAAA-MM-JJ` | dès que le créneau est confirmé par écrit, pas le jour du rendez-vous |
| `Prochaine action` | entrée datée `[JJ/MM] …` ajoutée à la suite | à chaque étape |
| `Etat` | une valeur qui existe déjà | seulement aux transitions réelles (voir `references/airtable-schema.md`) |

## Règles

- **Le champ du prénom de l'enfant s'appelle `Enfant`**, pas `Prénom enfant` : une formule sur le second nom renvoie une erreur 422 sans dire quel champ est faux. Lire deux fiches non filtrées avant d'écrire la formule.
- **`Prochaine action` est un journal, pas un résumé.** On ajoute une entrée datée séparée par ` | ` : l'information, la preuve (identifiant du message envoyé ou du fil) et l'action suivante. On relit la valeur complète avant l'écriture (l'écriture remplace le champ fourni) et on n'efface pas l'historique.
- **Aucun état inventé.** Les valeurs en service : `Prospect`, `RDV 1`, `RDV 2`, `RDV 3`, `Validé`, `En adaptation`, `Intégré`, `Alumni`, `Suspendu`, `Désisté`, `Non retenu`. Ne jamais créer une option par conversion automatique de type : si une valeur manque, le dire à la personne responsable.
- **Hook vice-trésorerie** : aucun mail à `{{emails.vice_tresorerie}}` pour un simple créneau fixé. Les déclencheurs restent la date d'adaptation (fixée ou modifiée), les impôts, le RIB, et les passages à `Validé`, `En adaptation` ou `Intégré`.
- **Le cas « la famille a répondu oui, rien n'est parti »** : avant d'inscrire une date, vérifier qu'un message envoyé de confirmation existe dans le fil. Un accord de la famille sans notre confirmation est une fiche en attente de notre action, pas un créneau tenu.

## Relecture

Relire la fiche après écriture et afficher `Etat`, `Date RDV n` et la fin de `Prochaine action`. Un code de succès ne prouve rien, la relecture prouve.

## Champs à vérifier avant un mail famille

`Genre`, `Date de naissance`, `Adresse`, `Email Parent 2`, `Tél Parent 1` et `2`, professions des deux parents. Un champ vide ne déclenche jamais un mail séparé : la demande s'intègre au mail en cours (« Au passage, j'en profite pour vous demander … afin de compléter votre fiche »). Fiche complète = aucune question à ajouter, et le dire dans le compte rendu à la personne responsable.


---

# Référence : recrutement-workflow/references/filoue-questionnaire.md

# Questionnaire famille : copie, partage en édition, lien

Le questionnaire famille est le tableur de l'enquête CAF que chaque famille remplit. Le modèle est `{{drive.questionnaire_modele}}`.

## Le motif en 5 étapes

1. **Copier le modèle** et nommer la copie `<nom du questionnaire> - Famille {Nom}` (une copie par famille).
2. **Ranger la copie dans le dossier Drive de la famille** (le dossier d'inscription de l'enfant, une fois créé). Le dossier des modèles du dossier d'inscription (`{{drive.dossier_modeles_inscription}}`) ne sert qu'en attendant la création du dossier famille. Avant d'ouvrir l'accès à une famille, vérifier (1) que le fichier est bien la **copie de la famille** (son nom contient « Famille X ») et non le modèle, (2) son emplacement. Si la copie est dans le dossier des modèles, la déplacer dans le dossier de la famille (le lien existant reste valide), puis donner l'accès, puis relire l'emplacement et les permissions.
3. **Donner l'accès éditeur aux deux parents** (leurs adresses, une par parent). Un accès « lecteur » ou « toute personne disposant du lien » ne permet que de LIRE : la famille ne peut pas remplir et demande l'accès éditeur. Donner l'accès éditeur dès la création de la copie.
4. **Récupérer le lien de la copie** et l'inclure dans le mail à la famille.
5. **Ne JAMAIS lier le modèle original** : toujours la copie.

## Pièges

- Une demande d'accès peut venir d'une **3e adresse mail** de la famille, absente d'Airtable. Ne pas donner l'accès sans avoir vérifié qu'elle appartient à la famille, puis ajouter l'adresse à la fiche si la personne responsable le valide.
- Quand on écrit aux deux parents ensemble, les saluer tous les deux par leurs prénoms (voir `references/exemples-ton.md`).
- Les pièces du questionnaire complété sont à suivre dans la feuille de suivi (catégorie C, voir `references/etat-completude-dossiers.md`).


---

# Référence : recrutement-workflow/references/gmail-api-send.md

# Brouillons Gmail : règles valables pour tout connecteur

Le plugin rédige la réponse, la présente dans la conversation et crée le brouillon dans le bon fil Gmail. Il ne l'envoie qu'après un accord explicite (« envoie ») de la personne responsable. Si la plateforme ne permet pas l'envoi, la personne envoie elle-même depuis Gmail. Un accord de principe sur le fond n'est pas une validation du texte exact. Cette référence regroupe ce qui vaut pour tout connecteur Gmail.

## Répondre dans le bon fil

- Le brouillon de réponse se crée **dans le fil existant**, en répondant au **dernier message de la famille** (le sien, pas le nôtre : sinon le destinataire devient l'alias de recrutement).
- Expéditeur : l'alias `{{emails.recrutement}}`, jamais l'adresse personnelle de la personne responsable.
- Destinataires : relire le message d'origine (De, Copie, À) et reprendre les deux parents. Le second parent peut être en copie si l'expéditeur du message est le premier.
- Objet : celui du fil, précédé de « Re: » (ne pas inventer un nouvel objet pour une réponse).
- Les en-têtes de rattachement au fil (identifiant de message cité) peuvent manquer chez certains fournisseurs de messagerie : ce n'est pas bloquant si le brouillon est bien rattaché au fil.
- Pour un premier contact, un fil neuf est normal.

## Relire le brouillon avant de le présenter

Relire le brouillon créé (pas la réponse de l'outil de création) et contrôler : expéditeur (l'alias `{{emails.recrutement}}`), destinataire, copie, objet, fil de rattachement, liste des pièces jointes (nom et type). La réponse d'un outil de création ne prouve pas le routage.

- **Un brouillon corrigé après sa création** : supprimer l'ancien et en créer un neuf, ou le mettre à jour, puis relire. Ne pas laisser deux versions.
- **Ne pas affirmer qu'un brouillon est prêt sans l'avoir relu.** Si le brouillon annoncé a disparu (supprimé, envoyé à la main depuis Gmail), vérifier dans le fil s'il existe un message envoyé correspondant avant de rédiger de nouveau.

## Le corps : écrire une seule fois

Retaper un texte validé produit des fautes que la relecture ne montre pas : les accents sautent (« reunion », « creche »). Écrire le corps **une seule fois** et ne plus le retaper entre la validation et l'envoi. Si le texte validé contient des accents, le brouillon doit en contenir aussi. **Ne pas réparer après coup par un second mail** : deux messages identiques dans le même fil coûtent plus au destinataire que l'accent manquant. Signaler le défaut à la personne responsable avec le texte exact parti et la laisser décider d'un renvoi.

## Format

- Texte brut d'abord, version HTML ensuite quand une mise en valeur est utile (certains clients ne lisent que le texte brut).
- Pas de markdown `**texte**` dans le texte brut : les astérisques s'afficheraient tels quels.
- HTML sobre : police sans empattement, pas de style complexe, pas d'image intégrée.
- Noms d'affichage des adresses (De, À, Copie) : **ASCII uniquement**, sinon adresse seule. Un nom avec accents peut faire refuser le mail ou le faire partir du mauvais compte. Exemple d'expéditeur : `L'equipe Recrutement <{{emails.recrutement}}>`.

## Pièces jointes

- Le **menu de la semaine** (envoyé par `{{emails.cuisine}}`, libellé `{{gmail.libelle_menus}}`) se joint aux brouillons de première réponse et de confirmation du RDV 1.
- Pour renvoyer une pièce reçue, la récupérer depuis le message d'origine (relire la liste des pièces jointes du message complet) et vérifier qu'elle s'ouvre avant de la joindre.
- Les noms de fichiers peuvent contenir des accents, y compris sous forme décomposée : comparer sans tenir compte de la normalisation Unicode ni de la casse, et joindre sous un nom simple.
- Le type du fichier joint doit être le vrai (PDF, feuille de calcul, image), jamais un type générique.
- Après création, relire le brouillon : nom, type et taille de chaque pièce jointe sont la seule preuve que le fichier part.

## Mail à envoyer plus tard

Le plugin ne programme aucun envoi. Pour un mail à faire partir à une heure précise, créer le brouillon, le présenter et le faire valider, puis la personne responsable le programme elle-même dans Gmail (ou dit « envoie » au moment voulu). Voir `references/envoi-programme-et-relance-finale.md`.

## Libellés après envoi

Un message envoyé ne reçoit pas les libellés automatiquement. Après l'envoi, proposer d'appliquer `{{gmail.libelle_recrutement}}` (et `{{gmail.libelle_candidats}}` pour les familles actives) au message envoyé et aux messages entrants traités, et de marquer ceux-ci comme lus. Couvrir **tous les messages du fil** (reçus et envoyés) et les fils séparés de la même famille. Ne pas retirer le libellé parent quand on ajoute le sous-libellé. Fin de lot : la recherche `libellé + non lus` doit retomber à zéro.

## Envoi par erreur au mauvais destinataire

Un message parti vers l'alias de recrutement au lieu de la famille se met à la corbeille après avoir signalé l'erreur à la personne responsable et obtenu son accord. Si un message est parti chez la mauvaise famille, ne rien faire de plus sans sa décision : c'est l'anomalie la plus coûteuse.

## Préparer un lot de mails

Dans le tableau d'un lot de mails à traiter, écrire **« à lire »** avec l'identifiant du message pour tout mail entrant, jamais un résumé de son contenu supposé : le seul fait vérifiable à l'avance est la date, l'expéditeur et le sens. Chaque fil se relit avant de rédiger la réponse (un message annoncé comme une acceptation peut être une réserve).


---

# Référence : recrutement-workflow/references/gsheet-suivi-dossier.md

# GSheet de suivi dossier : lecture, mise à jour des statuts et vérification des pièces

Le Google Sheet de suivi des dossiers (`{{drive.suivi_dossiers}}`) liste, par famille, les pièces attendues et leur statut. Quand un mail (souvent un transfert interne de la trésorerie ou du secrétariat « pour info ») apporte des pièces du dossier d'une famille, mettre à jour ce suivi, pas seulement la fiche Airtable.

## Lire la feuille

- Structure type d'un suivi de dossier : colonne A = catégorie, B = document, C = statut (reçu, en attente, manquant), D = notes. La ligne 1 est l'en-tête.
- **Ne jamais compter les lignes de tête.** Les catégories vides, les en-têtes et les lignes vides décalent les numéros : ce qui semble être « la ligne 15 » peut être la ligne 17. Commencer par lire toute la feuille en listant chaque ligne avec son numéro réel (au moins les colonnes A à D), puis repérer la ligne visée dans cette liste.
- Si une cellule a du contenu dans une colonne de décalage, le reste de la ligne est poussé : lire les quatre premières colonnes pour voir ce qui est vraiment où.

## Mettre à jour les statuts

1. Écrire uniquement les cellules concernées (par exemple la colonne C du statut et la colonne D de la note de la ligne visée), jamais la ligne entière sauf si on veut vraiment la réécrire. Une écriture remplace le contenu des cellules ciblées.
2. Regrouper une plage contiguë en une seule écriture (par exemple quatre documents qui passent à « reçu » d'un coup) plutôt qu'une écriture par cellule.
3. Mettre dans la note ce qui permet de s'y retrouver : date de réception et format (« Reçu le JJ/MM (PDF) »).
4. **Relire la plage après écriture** et confirmer que la bonne ligne a changé. Si une écriture a touché la mauvaise cellule, la corriger explicitement, sans réécrire toute la colonne.
5. Si l'écriture échoue parce que la plage n'existe pas, relire la feuille avant de réessayer.

## Piège : le suivi peut être en retard sur la réalité

- Une famille peut envoyer ses pièces à la trésorerie (ou par un autre canal) sans que le fil recrutement le sache : les lignes restent « en attente » jusqu'au transfert interne. Ne pas conclure « manquant » sur la seule base du suivi.
- Quand un transfert « pour info » arrive (trésorerie vers recrutement, présidence ou secrétariat), il n'y a aucune réponse à envoyer. Réconcilier par les **noms de fichiers** des pièces jointes (par exemple un avis d'imposition dont le nom indique l'année de revenus attendue : voir `references/checklist-dossier.md`), puis mettre à jour :
  1. le suivi : statuts en colonne C et notes en colonne D des lignes concernées ;
  2. la fiche Airtable : `Notes famille` en **concaténant** à la valeur existante (jamais d'écrasement) et `Prochaine action` datée.
- Lister ce qui reste réellement en attente après la réconciliation (par exemple carnet de vaccination, certificats médicaux avant l'adaptation) pour décider d'une relance.


---

# Référence : recrutement-workflow/references/labels-gmail.md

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


---

# Référence : recrutement-workflow/references/mails-diffusion-familles.md

# Diffuser un document à plusieurs familles (mails administratifs ponctuels)

Cas type : envoyer une nouvelle version d'un document (fiche d'autorisation, règlement, formulaire) fourni par `{{direction.prenom}}` (`{{direction.fonction}}`) à toutes les familles arrivées depuis une date donnée, plus une réponse à `{{direction.prenom}}` et, au besoin, un mail dédié à une famille qui avait demandé le document. Tous les mails partent depuis l'alias `{{emails.recrutement}}`. Le plugin crée les brouillons, les présente, et n'envoie qu'après « envoie » ; chaque mail est relu après envoi.

## Réponse de premier contact (RDV 1) : reprendre le modèle, jamais le paraphraser

- Le mail de premier contact reprend le **texte intégral** du modèle `{{modeles.premier_contact}}` de la table des modèles (`{{airtable.table_templates}}`) : la présentation, l'âge minimum et la méthode pédagogique, les **3 étapes en puces**, le lien du dépliant, le bloc « informations à (re)préciser ».
- Structure attendue : présentation (« Je m'appelle {{responsable.prenom}} et je suis {{responsable.fonction}}... »), âge minimum (`{{creche.age_minimum}}`) et méthode pédagogique, les 3 étapes détaillées (durées, présence obligatoire des deux parents, créneau du RDV 2), lien du dépliant (`{{drive.depliant}}`), demande des informations pour l'inscription au RDV 1 (naissance de l'enfant, date d'inscription, professions, coordonnées). Pour une famille en préinscription (futur parent, entrée dans plus de 12 mois), c'est ce modèle complet qui s'applique, pas une réponse courte.
- Seules les mentions datées sont adaptées : la promo visée (« Notre recrutement pour la rentrée AAAA n'est pas encore ouvert ») et l'absence de créneau (« aucune date n'est fixée pour l'instant, je vous préviendrai dès qu'un créneau sera programmé », qui remplace la période indiquée dans le modèle).
- Quand l'enfant n'est pas encore né, ajouter : « Date de naissance (ou date prévue) et prénom de votre enfant ».
- L'objet est celui du modèle (« {{creche.nom}} : informations et processus de recrutement »), même si le mail entrant portait un objet vague (« Info ») : l'objet explicite prime sur le « Re: » du fil.
- **Le modèle est la référence littérale** : le recopier, ne pas le réécrire de mémoire. Une version paraphrasée est refusée.
- La demande de visite d'une famille de futurs parents ne se traite pas à part : c'est l'étape 2 du modèle (observation à la crèche avec l'enfant), possible après la naissance.

## Identifier les destinataires (« nouveaux arrivants depuis une date »)

- Source : table `Familles`, champ **Adaptation souhaitée** = date d'arrivée réelle. Filtrer sur cette date, pas sur l'état : une fiche encore en `En adaptation` peut être arrivée bien avant la date de coupure et doit alors être exclue.
- Récupérer la table entière (lecture paginée) et filtrer ensuite sur la liste obtenue, sans multiplier les requêtes.
- Prendre les **deux parents** (Parent 1, Parent 2 et leurs adresses) : les mails famille partent aux deux.
- Une famille qui a demandé le document reçoit un **mail dédié** (formulation « que vous m'avez demandée ») et **pas** en plus le mail générique : pas de doublon.

## Forme des mails

- **Un mail par famille**, jamais de copie cachée groupée : cela permet de nommer les parents et de vérifier chaque destinataire.
- Salutation : « Bonjour <Parent 1>, bonjour <Parent 2>, » (adapter au registre `{{style.adresse_familles}}`). Clôture « Merci et bonne semaine ! » puis la signature `{{responsable.signature}}`.
- Mail à `{{direction.prenom}}` : salutation et registre habituels du fil. Quand `{{direction.prenom}}` propose de remettre lui-même un document, répondre qu'on diffuse depuis le recrutement et lui demander de ne rien faire : on garde la trace de l'envoi.
- Expéditeur : toujours l'alias `{{emails.recrutement}}`, jamais l'adresse personnelle (les familles ne doivent pas la voir).
- Pas de tiret cadratin dans le corps, pièce jointe nommée avec une apostrophe droite (une apostrophe typographique se dégrade en caractères illisibles chez certains clients).
- Consigne de forme donnée après présentation du brouillon (« commence par Bonjour ») : ne réécrire que le point demandé, présenter le bloc tel qu'il partira, puis attendre l'accord pour envoyer.

## Contrôles après envoi

- **Relire chaque mail envoyé** : libellé « envoyé » présent, expéditeur réel (l'alias, pas le compte connecté) et **présence de la pièce jointe**. Le nombre de pièces jointes attendu est celui des mails famille, pas celui du mail interne.
- Tracer dans Airtable : une ligne datée `[JJ/MM]` dans `Notes famille` des fiches concernées. Relire la valeur courante avant d'écrire, jamais de concaténation à l'aveugle (une écriture remplace tout le champ).

## Pièges

- Une réponse posée dans un fil peut apparaître dans une conversation séparée côté Gmail : la livraison est correcte chez le destinataire, ne pas renvoyer pour « corriger ».
- Document reçu d'un tiers et destiné à devenir un modèle : le ranger dans le dossier Drive des modèles du dossier d'inscription (`{{drive.dossier_modeles_inscription}}`) sous `TYPE - objet - AAAA-MM-JJ.ext`, puis **relister le dossier** comme preuve du rangement.
- Un document « nouvelle version » remplace l'ancien : le dire dans le corps du mail (« elle remplace les documents précédents sur ce point »), sinon les familles continuent d'envoyer l'ancienne fiche.


---

# Référence : recrutement-workflow/references/mails-tresorerie-et-verification-envois.md

# Mails trésorerie en Cc et vérification des envois

## Mails de la trésorerie en Cc du recrutement (RIB, avis d'imposition, justificatifs)

Quand la trésorerie (`{{emails.tresorerie}}`) ou la vice-trésorerie (`{{emails.vice_tresorerie}}`) écrit à une famille avec `{{emails.recrutement}}` en Cc (objets type « RIB », « Avis d'imposition », « justificatifs »), il s'agit presque toujours d'une famille **active** de la base (validée ou en adaptation), pas d'un dossier inconnu.

- L'objet peut reprendre un nom de fichier (par exemple « RIB - Avis d'imposition Durand ») qui ne contient ni le prénom de l'enfant ni les deux noms de parents. **Chercher la fiche par le prénom de l'enfant ET par les noms des parents** avant de conclure « famille absente d'Airtable ». La recherche d'Airtable est floue : une recherche sur un prénom peut remonter une autre famille, donc croiser plusieurs requêtes (nom complet, prénom de l'enfant, adresse du parent) avant de créer une fiche ou de déclarer une absence.
- La demande de la trésorerie fait foi pour la pièce attendue. Tracer la demande et la relance dans la fiche (`Prochaine action` datée) même si l'action est portée par la trésorerie : un échange de la vice-trésorerie avec une famille, passé en Cc du recrutement, se trace dans `Notes famille` ou `Prochaine action` (entrée `[JJ/MM]`) même sans action du recrutement.
- Une pièce envoyée directement à la vice-trésorerie **n'arrive pas dans le Drive** : lui demander de la transmettre à `{{emails.recrutement}}` pour qu'elle rejoigne le dossier de l'enfant.

## Champs journaux dans Airtable

`Prochaine action` et `Notes famille` sont des **journaux datés** : l'historique complet reste dans le champ, chaque entrée préfixée `[JJ/MM]`. Toujours lire la valeur actuelle puis concaténer. Une écriture remplace tout le champ : ne jamais écraser.

## Vérifications après envoi

- **Relire le message envoyé après chaque envoi** : destinataire (To et Cc), expéditeur réel, objet, pièces jointes. Une réponse construite sur un fil dont le dernier message est parti d'une autre adresse (par exemple l'adresse personnelle et non l'alias) peut partir vers la mauvaise adresse. Si le destinataire est faux, le signaler à la personne responsable, qui décide de la suite.
- **L'expéditeur est l'alias `{{emails.recrutement}}`**. Un nom d'affichage accentué peut faire réécrire silencieusement l'expéditeur vers le compte principal : vérifier l'expéditeur réel après envoi, et préférer un nom d'affichage sans accent (« L'equipe Recrutement {{creche.nom_court}} ») quand le connecteur ne garantit pas l'alias.
- **Mails transactionnels** (facture ou notification d'un service en ligne) : l'adresse de l'expéditeur n'est pas une boîte lue, mais l'en-tête de réponse (Reply-To) porte l'adresse humaine. Vérifier le destinataire après envoi.

## Réponse à une préinscription

Pour une famille qui écrit en préinscription (futur parent, entrée à plus de 12 mois), la réponse s'appuie sur le modèle `{{modeles.premier_contact}}` de la table des modèles, pas sur une version courte : structure complète (présentation, âge minimum et méthode pédagogique, 3 étapes détaillées avec durées et présence des deux parents, lien du dépliant, demande des informations d'inscription), adaptée à la promo visée, sans inventer de date de RDV 1. Règle complète : `references/mails-diffusion-familles.md`.

## Mettre à jour le suivi des pièces

Les statuts du Google Sheet de suivi se mettent à jour selon `references/gsheet-suivi-dossier.md`.

Les statuts du suivi **ne prouvent rien** : une pièce reçue peut n'avoir jamais été cochée. Avant d'annoncer une relance sur une pièce manquante, **ouvrir le Drive et lire le document**, puis comparer à la ligne du suivi. Une pièce annoncée manquante à tort coûte une relance inutile et décrédibilise le suivi. Attention aussi au **nom de fichier trompeur** : un fichier nommé « vaccins » peut être un certificat de vaccination de PMI et non un carnet, ou porter une date qui n'est pas celle du document. Lire la pièce, pas son nom.

## Calendrier de la vice-trésorerie

Le calcul du taux horaire et le prélèvement sont côté trésorerie, mais ils dépendent d'une échéance que le recrutement doit alimenter :

- la date d'adaptation doit être connue de la vice-trésorerie **avant le jour limite du mois précédent** fixé par elle (le mandat de prélèvement est lancé le {{tresorerie.jour_mandat}} du mois) ;
- le point de départ de la facturation est `{{tresorerie.debut_facturation}}` et le prélèvement tombe en début de mois suivant.

Une date transmise après la limite décale le prélèvement d'un mois. Règle qui reste vraie : **tenir la date d'adaptation à jour dans la fiche (`Adaptation souhaitée`) dès qu'elle est posée**, et la communiquer à la vice-trésorerie sans attendre. La date d'adaptation vit dans Airtable, pas dans le Drive ni dans le suivi des pièces. L'existence d'une date dans Airtable ne prouve pas qu'elle a été transmise : vérifier l'envoi. Échéances, fermeture annuelle et état des échanges : `references/contraintes-vice-tresorerie.md`.

L'échéance se heurte au calendrier réel : le jour limite peut tomber un week-end ou pendant une fermeture de la crèche. La date limite réelle est alors le dernier jour ouvré avant, et une entrée juste après une fermeture se tranche plusieurs semaines à l'avance. **Une fiche `Validé` avec une date d'adaptation proche et sans dossier constitué est un signal d'alerte.**

## Avis d'imposition : l'année et le nombre comptent

- La trésorerie calcule le taux horaire sur l'avis d'imposition de l'**année N-2** (avis établi en N-1, sur les revenus de N-2, N étant l'année du taux). Un avis plus récent est refusé pour le taux de l'année en cours. À chaque changement d'année civile, la pièce attendue passe à l'avis établi l'année précédente : pour une entrée en début d'année, demander le bon millésime.
- **Un avis par parent** ayant la charge de l'enfant. Les revenus du second parent comptent tant que le couple n'est pas séparé, même s'il vit à l'étranger.
- **Vérifier l'année AVANT de cocher la ligne.** Un fichier dont le nom indique la bonne année peut contenir un autre millésime. Lire l'en-tête du document (« avis établi en … », « impôt sur le revenu … ») ; ne pas se fier au nom du fichier, qu'un renommage a pu rendre générique. Si la première page n'a pas de texte exploitable, lire l'en-tête de la page suivante ou regarder le rendu image (`references/verification-pieces-visuelle.md`). Les montants peuvent sortir dans le désordre : apparier libellé et montant par position avant de citer un chiffre.
- **Deux millésimes, deux noms.** Quand le dossier contient deux avis, mettre l'année dans le nom (`IMPOTS - Famille Durand - AAAA (revenus AAAA).pdf`). Un nom générique masque le mauvais millésime. Renommer l'ancien, ne jamais jeter de pièce.
- **Base de calcul : celle fixée par le règlement intérieur de la crèche.** Ne jamais transmettre un autre montant de l'avis à la place.
- **Changement de situation financière ou familiale** (chômage, naissance, divorce) : le règlement prévoit une révision sur justificatifs. C'est la seule réponse factuelle à une famille qui demande un aménagement du taux : citer la clause, ne pas l'apprécier soi-même, router vers la vice-trésorerie.
- Le libellé de la ligne dans le suivi doit dire qu'il faut **un avis par parent**, sinon la pièce manquante ne se voit dans aucun outil.

## Le règlement intérieur, source de droit

Une famille qui conteste un montant, demande un aménagement ou interroge les permanences se répond avec le règlement intérieur, **citation à l'appui, jamais de mémoire**. Il est versionné : utiliser la version en vigueur (la copie locale peut être périmée). Ce qui relève du recrutement : **citer la clause et router l'appréciation vers la trésorerie**. Ne jamais trancher soi-même un montant, un aménagement ou une exception.

## Répondre à un mail de reproche sur le process

Déclencheur : la vice-trésorerie écrit que le process ne suit pas ou qu'elle n'a pas eu les informations à temps.

Méthode, dans cet ordre :

1. **Reconstruire la chronologie avant d'écrire**, depuis les sources et non de mémoire : fil Gmail complet (y compris les échanges des mois précédents), `Prochaine action` de la fiche, suivi des pièces, contenu du dossier Drive, document de passation.
2. **Trancher qui avait quoi, et quand** : date d'adaptation fixée et transmise ou non, pièces reçues par la trésorerie à quelle date, fenêtre d'échéance ouverte ou non.
3. **Tenir trois blocs** : (a) la contrainte que le recrutement ne connaissait pas, dite factuellement et sans reproche ; (b) ce qui est de son côté, avoué nommément ; (c) ce qui ne l'est pas, adossé à des dates. Phrase qui fait le travail : « sans qu'on me l'écrive, je ne peux pas deviner qu'une date est critique pour vos traitements ».
4. **Répondre par un dispositif, pas par un argument de ton** : accès à Airtable, tenue de la date d'adaptation dans la fiche, correction de la checklist, échéance inscrite dans la passation.
5. **Clore par « Prochaines actions »** : deux listes courtes (« De ton côté » / « De mon côté »), chaque ligne actionnable et nommée, plus ce qui relève de la famille. Terminer par « Ok pour toi ? » avant la signature.
6. **Ne rien envoyer sans accord.** Présenter le brouillon entier (To, Cc, objet, corps) en clair et le créer dans le fil, avec tous les participants du fil en copie ; envoi seulement après « envoie ». Elle ajuste les destinataires dans Gmail si besoin.

Écarter en une ligne les propositions qui exposent des données nominatives (par exemple annoncer des dates d'adaptation dans un groupe de parents), avec l'alternative retenue (mail direct).

## Où vivent les pièces

- **Airtable** : table `Familles` (`{{airtable.table_familles}}`), une fiche par enfant. Champs de pilotage : `Etat`, `Adaptation souhaitée`, `Dossier Drive`, `Suivi GSheet`, `Prochaine action` (journal daté).
- **Suivi des pièces** : un Google Sheet par enfant, checklist pièce par pièce, avec les sections trésorerie. La date d'adaptation n'y figure pas.
- **Drive** : `{{drive.dossier_familles}}`, un dossier par enfant, pièces nommées `TYPE - Titulaire - AAAA-MM-JJ.ext`.
- **Document de passation** : « qui fait quoi », règles de validité des pièces, index du Drive. On le met à jour quand une échéance nouvelle apparaît.

## Contrôles à chaque revue de pipeline

1. **Fiche active sans dossier** : état `Validé` ou `En adaptation` avec `Dossier Drive` ou `Suivi GSheet` vide.
2. **Millésime de l'avis d'imposition** : une pièce marquée reçue ne dit pas le bon millésime. Vérifier le libellé ET la pièce.
3. **Suivi décalé** : certaines lignes perdent leur libellé de document et portent la note dans une autre colonne. Une ligne au libellé vide n'est pas une pièce manquante : le dire, ne pas la compter comme absente.

**La checklist des pièces vit à trois endroits, corriger les trois** : le PDF du dossier d'inscription envoyé aux familles (dossier `{{drive.dossier_modeles_inscription}}`), qui détermine ce que les familles envoient ; la référence `references/checklist-dossier.md` ; et les suivis de pièces. Une correction faite dans un seul endroit laisse la famille n'envoyer qu'une pièce.

## Deux réflexes de fin de session

- Quand la personne dit « j'ai ajusté et envoyé », relire le dernier message du fil (libellé envoyé, To, Cc, corps) : ses ajustements changent la copie et parfois le corps, le brouillon déposé n'est pas ce qui est parti.
- Quand elle demande de « relire ma réponse et sortir les prochaines étapes », le livrable est un **inventaire par catégorie** (documents à mettre à jour, droits à ouvrir, données à corriger, relances familles, relances côté partenaire, échéances, décisions à prendre) avec ce qui bloque quoi et ce qui est exécutable tout de suite. Pas un récit.


---

# Référence : recrutement-workflow/references/nettoyage-pipeline-airtable.md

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


---

# Référence : recrutement-workflow/references/nomenclature-familles.md

# Nomenclature des familles, ton avec la direction, envoi programmé

## 1. Nommer une famille quand on parle à `{{responsable.prenom}}`

Une famille du recrutement se désigne par le prénom de l'enfant, suivi des prénoms des parents entre parenthèses :

    <prénom enfant> (parent1/parent2)

Exemples fictifs :

- `Léo (Camille/Sami)`
- `Inès (Julie/Marc)`
- bébé pas encore né, prénom inconnu : `bébé à naître (Aïcha/Karim)`

Règles :

- Jamais le nom de famille seul pour identifier une famille.
- Vaut partout où l'on parle à `{{responsable.prenom}}` : réponses, récaps, titres d'événements d'agenda, notes Airtable.
- **Titres d'événements d'agenda** : `RDV1 - Recrutement - Léo (Camille/Sami)`, `RDV2 - Présence à la crèche - Léo (Camille/Sami)`, `RDV3 - Validation - Léo (Camille/Sami)`. Une session collective liste les familles, séparées par ` + `.
- Deux enfants du même prénom sur la même promo : la règle lève l'ambiguïté d'elle-même, pas besoin de préciser le nom.
- **Ce format ne sort jamais dans un mail.** Dans les mails aux familles, on garde « aux parents de [Prénom] » et on s'adresse aux parents par leur prénom. Dans les mails à des tiers (`{{direction.prenom}}`, équipe), écrire « la famille de Léo », et « team Léo » pour un mail équipe (voir `references/rdv2bis-observation-equipe.md`). Le format entre parenthèses est un code interne entre la personne responsable et l'assistant. Confondre les deux registres est une erreur à corriger.

## Retrouver une fiche : prénom de l'enfant ET noms des parents

- Un mail de la trésorerie en Cc du recrutement concerne une famille du pipeline : ne PAS conclure « famille absente d'Airtable » sur une recherche par nom de famille seul. Chercher aussi par prénom de l'enfant et par adresse des parents.
- La recherche Airtable est floue : un prénom peut remonter la fiche d'une autre famille. Avant de créer une fiche ou de déclarer une absence, croiser plusieurs requêtes (nom complet, prénom de l'enfant, adresse du parent).
- **Deux fiches peuvent porter le même prénom d'enfant.** Le prénom seul ne désigne personne : trancher sur `Parent 1`, `Parent 2`, `Email Parent 1`, jamais sur `Enfant`. Discriminant utile quand les deux fiches se ressemblent : lire la fin de `Prochaine action`, qui porte l'historique des relances ; celle qui cite le mail du jour est la bonne.
- `Prochaine action` et `Notes famille` sont des journaux : relire la valeur, concaténer une ligne `[JJ/MM]`, jamais écraser. Après écriture, relire la fiche et vérifier que **l'autre** fiche n'a pas bougé.

## 2. Ton des mails à `{{direction.prenom}}` (`{{direction.fonction}}`)

Consigne : « plus droit au but, tout en mettant les rondeurs ».

- Ton chaleureux, calqué sur les échanges réels du fil (même registre, même salutation).
- Court : une info par paragraphe, pas de listes à puces, pas de rappel du contexte que `{{direction.prenom}}` connaît déjà (il ou elle suit le dossier).
- Une rondeur tous les deux paragraphes, et **finir par une question ouverte** (par exemple sur le remplissage d'ici quelques mois), jamais par un menu d'options ni par un récapitulatif.
- Clôture : « Merci et bonne semaine à toute l'équipe ! » puis le prénom `{{responsable.prenom}}`.
- Ne jamais affirmer un fait non vérifié sur une famille (par exemple « la famille est toujours partante »). Dire ce qu'on sait et quand on le saura, puis vérifier avant d'envoyer.

## 3. Mail à envoyer à une date ou une heure précise

Demande type : « envoie ce mail lundi à 8h ».

Le plugin ne programme aucun envoi automatique et n'envoie qu'après un accord explicite (« envoie ») :

1. Créer le brouillon Gmail et le faire relire. Si une phrase du brouillon risque de devenir fausse d'ici la date d'envoi (par exemple la famille est relancée entre-temps), le dire.
2. Rappeler à `{{responsable.prenom}}` que l'envoi se fait de son côté, à la date voulue, depuis le brouillon (fonction « programmer l'envoi » de Gmail) après une dernière relecture : destinataires, expéditeur `{{emails.recrutement}}`, objet, pièces jointes.
3. Si le contenu change avant l'envoi, recréer le brouillon avec la phrase corrigée et signaler la retouche.
4. Quand on convertit une heure, raisonner dans le fuseau de la crèche (`{{creche.fuseau}}`) et tenir compte du passage heure d'été / heure d'hiver. Vérifier la date et l'heure affichées dans Gmail après programmation.


---

# Référence : recrutement-workflow/references/ocr-phone-photos.md

# Lecture de photos de téléphone et de pièces scannées

## Problème

Une personne de l'équipe partage un message de famille candidate ou une pièce de dossier sous forme de photo de téléphone (notes, fil de messagerie, certificat). Le texte est souvent mal cadré ou penché, avec des reflets ou des ombres, parfois manuscrit, en petits caractères.

## Méthode de lecture

1. Lire l'image avec la vision ou la lecture de texte disponible dans l'outil. Une photo n'a aucune couche texte : seule la lecture de l'image (vision ou reconnaissance de caractères) fonctionne.
2. Si le résultat est mauvais, améliorer l'image avant une seconde tentative : recadrer, redresser, passer en niveaux de gris, augmenter le contraste, agrandir. Ne pas multiplier les essais au-delà de deux ou trois : au-delà, le taux de succès ne change pas.
3. **Ne jamais compléter ce qu'on ne lit pas.** Une valeur illisible reste `indéterminé`, elle n'est jamais devinée (nom, date, montant, numéro). Voir `references/parsing-pieces-photographiees.md` pour la règle d'écriture du rapport.
4. Quand les tentatives échouent, **demander la retranscription à la personne responsable** plutôt que de brûler du temps sur des essais répétés.

## Limites connues

- Les photos de messages de téléphone passent rarement bien : le taux de succès est bas.
- Les dates manuscrites des carnets de vaccination ne sont pas lisibles de façon fiable : signaler la pièce comme reçue avec les vaccins visibles (noms imprimés) et noter que les dates restent à confirmer si besoin.
- Les écritures manuscrites sont lues moins bien que le texte imprimé : les titres de documents suffisent souvent pour identifier la pièce.

## Identifier le type d'un document scanné

Pour un PDF scanné de plusieurs pages (dossier famille), regarder chaque page et chercher le titre du document. Titres attendus dans un dossier d'inscription : bulletin d'adhésion, contrat d'accueil, convention d'entrée, remise des clés, droit à l'image, personnes autorisées, autorisation de sortie, administration médicamenteuse, intervention médicale d'urgence, fiche de renseignements médicaux. Pièces à joindre : bulletin n° 3 du casier judiciaire, attestation d'honorabilité, certificat d'aptitude médicale, avis de situation déclarative à l'impôt, RIB (IBAN). Ignorer les accents et la casse pour la comparaison.

Un gros PDF scanné peut regrouper plusieurs pièces : identifier chaque page avant de conclure qu'une pièce manque (`references/verification-pieces-visuelle.md`).


---

# Référence : recrutement-workflow/references/parsing-pieces-photographiees.md

# Pièces photographiées et scannées : lire avant de conclure

Un audit de dossier fondé sur la seule couche texte déclare à tort des documents « manquants » ou « non signés » alors qu'ils sont au dossier. Cette règle s'applique avant toute conclusion d'absence.

## Pourquoi la couche texte ne suffit jamais

Un dossier famille contient trois sortes de pièces que l'extraction de texte ne voit pas :

- les **photos** de certificats, carnets de vaccination, RIB, preuves de virement (une photo n'a aucune couche texte) ;
- les **tampons image** posés sur un formulaire ;
- les **signatures manuscrites**, qui sont soit un tracé vectoriel, soit un tampon image, soit des pixels dans un scan.

Exemple type : un certificat de vaccination et un certificat médical d'admission envoyés en deux photos au nom générique (`IMG_0001.jpeg`, `IMG_0002.jpeg`) sont classés « indéterminés » par l'extraction texte, alors que ce sont deux pièces attendues. Un bulletin d'adhésion signé à la main et daté ne montre rien à la lecture texte.

## Méthode

1. **Repérer les pièces sans couche texte** : fichiers dont la première page ne rend aucun caractère, et toutes les images. Un dossier de cinq familles en compte facilement une trentaine.
2. **Préparer les pages** : rendre chaque page en image (200 dpi suffit, 300 dpi pour une zone de signature à trancher) et réduire les photos de téléphone à environ 2500 pixels de côté.
3. **Lire chaque page**, avec une seconde passe pour les pages mal orientées : plusieurs photos de carnet de vaccination sont prises à l'envers, et sans cette passe un certificat médical reste invisible. Conserver, par page, la lecture la plus riche.
4. **Garder l'origine** : chaque extrait lu est rattaché à sa page, pour que le rapport puisse citer la page exacte.
5. **Croiser** : la lecture donne le type de pièce, le titulaire, la date et les mentions attendues. Le rapport pièce par pièce se construit là-dessus, pas sur la couche texte.

## Ce qui reste à trancher à l'œil

La reconnaissance de texte ne restitue pas les champs manuscrits. Il reste à regarder :

- les **zones de signature** (une signature manuscrite est un tracé vectoriel invisible au texte et bien visible au rendu ; rendre toute la zone utile, bas de page à 300 dpi, plutôt que juger sur une vignette) ;
- les **dates manuscrites** et les **cases cochées** ;
- l'identité du titulaire quand deux parents partagent un même fichier.

## Règle d'écriture du rapport

- Une valeur non lue s'écrit `indéterminé`, **jamais** `non` ni `absent`. « Pas détecté » et « pas là » ne sont pas la même information.
- Une mention obligatoire (aptitude à la vie en collectivité, bulletin n° 3, absence d'incapacité) se cite avec l'extrait lu, ou s'écrit `indéterminé`.
- Lister à part les pages à vérifier visuellement, plutôt que de trancher en silence. Un dossier peut être complet et une signature absente : ce sont deux constats distincts.
- Ne pas recopier d'IBAN, de matricule, de numéro de casier ni d'adresse dans un livrable ou un rapport intermédiaire. Nommer la pièce, la date et le titulaire suffit.

## Poids des fichiers

Les photos et les scans sont aussi ceux qui pèsent le plus (une photo de carnet non redimensionnée peut dépasser plusieurs Mo). Redimensionner à l'archivage, pas après.


---

# Référence : recrutement-workflow/references/patterns-analyse-dossier.md

# Patterns d'analyse de dossier : diagnostic modèle vierge ou rempli

## Problème récurrent

Un PDF nommé « DOSSIER OK <Enfant> » peut être le modèle vierge ET contenir les données remplies en couche image (scans de formulaires manuscrits, tampons). L'extraction de texte ne voit que le texte du modèle. Ne jamais conclure avant d'avoir épuisé les trois passes.

## Diagnostic en 3 passes obligatoires

### Passe 1 : texte natif

Lire le texte de chaque page. Si le texte se limite au texte du modèle et à des champs vides (`____`), **ne pas conclure** : passer à la passe 2.

### Passe 2 : annotations de page, PAS les images

La règle « des images sur les pages formulaire = rempli » ne discrimine rien : les images d'un dossier rempli peuvent être identiques, octet pour octet, à celles du modèle vierge. Le discriminant réel est le **nombre et le type d'annotations par page** (texte saisi, tampons). Les annotations de texte libre portent la valeur saisie en clair : les lire.

### Passe 3 : rendu en haute résolution et lecture

Rendre chaque page formulaire en image (200 dpi minimum) et la lire. Si la lecture révèle des données (noms, dates, signatures), le PDF est rempli. Sans cette passe, un dossier complet peut être classé « vierge ».

## Piège symétrique

Un PDF nommé « OK » peut aussi être réellement le modèle non rempli. La procédure en 3 passes couvre les deux cas : ne jamais sauter une passe, ne jamais conclure à partir de la seule couche texte.

## Les mécanismes de remplissage et ce qu'ils imposent

| Mécanisme | Détection | Lisible ? |
|---|---|---|
| Modèle + annotations de texte libre | annotations de type texte libre | Oui, en texte |
| Modèle + tampons image | annotations de type tampon | Non, lecture de l'image requise |
| Scan raster pur | aucun texte, une image plein cadre, aucune annotation | Non, lecture de l'image requise |

Détail de la méthode et règle sur les signatures : `references/parsing-pieces-photographiees.md` et `references/verification-pieces-visuelle.md`.

## Règle dure : une absence de détection n'est pas une absence

Une pièce photographiée, un tampon ou une signature manuscrite ne laissent aucune trace dans la couche texte. Conclure « pièce manquante » ou « document non signé » sans lecture visuelle produit de faux diagnostics (vaccination et certificat médical déclarés manquants alors qu'ils étaient au dossier sous forme de deux photos). Avant d'écrire qu'une pièce manque ou qu'un document n'est pas signé : lire l'image, puis regarder le rendu.

Une case vide lue par reconnaissance de caractères vaut « indéterminé », jamais « non ».


---

# Référence : recrutement-workflow/references/pipeline-scan.md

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


---

# Référence : recrutement-workflow/references/point-completude-dossiers.md

# Point de complétude des dossiers (familles Validé)

Quand la personne demande l'état de complétude des dossiers d'inscription des familles `Validé`, suivre cet ordre :

1. **Lister les familles `Validé`** depuis Airtable (champs : `Dossier Drive`, `Suivi GSheet`, `Adaptation souhaitée`, `Prochaine action`).
2. **Lire chaque suivi de pièces** (Google Sheet) : c'est la source principale, avec un statut par document dans quatre catégories (dossier, pièces supplémentaires, trésorerie, à l'adaptation). Voir `references/gsheet-suivi-dossier.md`.
3. **Recouper avec le contenu réel du dossier Drive** : lister les fichiers du dossier de l'enfant. Un fichier présent mais non marqué = suivi à mettre à jour. Un manque confirmé des deux côtés = relance justifiée.
4. **Lecture de l'image seulement en cas de doute** : par exemple pour vérifier qu'un gros PDF scanné ne regroupe pas plusieurs pièces (dix pages = seulement les dix premières pages du formulaire). Voir `references/verification-pieces-visuelle.md`.
5. **Famille `Validé` sans dossier Drive** (adaptation lointaine) : rien à vérifier, c'est normal, le signaler simplement. L'alerte porte sur une adaptation proche sans dossier.

## Vérifier qu'une pièce n'est pas déjà arrivée par mail

Avant de relancer une famille sur des pièces manquantes, interroger Gmail sur les messages de ses adresses parents **avec pièces jointes**, bornés par date, et lister les pièces jointes des messages trouvés. Exemple type : une famille n'a envoyé qu'un seul mail avec pièces jointes (les deux PDF du dossier) : les autres pièces n'ont jamais transité par mail, la relance est justifiée.


---

# Référence : recrutement-workflow/references/post-rdv3-traitement.md

# Traitement post-RDV 3 (par lot) : modèles de mails par type de décision

Après une session de RDV 3, l'équipe débriefe en interne (messagerie, avec `{{direction.prenom}}`, `{{direction.fonction}}`) et tranche chaque famille. Quatre types de décision possibles. Chaque mail est présenté en brouillon, jamais envoyé sans validation.

## 1. GO validé

- Annonce de la validation et bienvenue, ton chaleureux.
- Confirmer la date d'adaptation si elle est déjà réservée.
- Rappeler les documents manquants sans pression (« pas de souci, quand vous serez de retour »).
- Mot gentil facultatif : « on va avoir de super familles l'année prochaine à la crèche ».
- Si pertinent, mentionner la progressivité de l'adaptation (voir plus bas).
- Annoncer qui prendra contact pour les détails (`{{direction.prenom}}`, à une date donnée).

## 2. GO sous condition (par exemple un parent absent au RDV 3)

- GO de principe, formulé positivement.
- La condition : les professionnels veulent rencontrer les deux parents « pour s'assurer que chaque parent est bien en phase avec le projet et l'esprit de la crèche ».
- Proposer le rendez-vous d'observation (voir `references/rdv2bis-observation-equipe.md`) : soit avec le parent absent et l'enfant, soit avec les deux parents et l'enfant, au choix de la famille.
- Proposer un calendrier en tenant compte des fermetures de la crèche.
- Demander si la date d'adaptation prépositionnée dans Airtable leur convient et vérifier leurs besoins particuliers.
- Si besoin, proposer la première date disponible : le premier jour possible après la dernière adaptation déjà calée, jamais le {{direction.jour_absence}} (vérifier dans Airtable les dates des familles `Validé`).
- **Ne PAS formuler comme un reproche au parent absent** : formulation neutre (« pour que vous puissiez découvrir le lieu »).

## 3. GO et échange sur la date

- Annoncer le GO avec plaisir (« c'est un grand plaisir pour nous »).
- Nudge subtil vers la date préférée de l'équipe, en s'appuyant sur l'âge de l'enfant (« une entrée à telle date, il aura alors tel âge, un âge où l'adaptation se passe généralement très bien, et l'équipe est prête à vous accueillir avec plaisir »), PUIS « nous comprenons tout à fait vos questionnements, prenez le temps d'en discuter ».
- Contextualiser avec ce que la famille a dit en séance (même si jamais écrit) : « évoquée lors de notre échange ».
- Proposer un appel de vive voix si c'est plus simple.
- Deux enfants du même prénom dans la base : vérifier la bonne fiche (voir `references/nomenclature-familles.md`).

## 4. No Go

- Merci pour la confiance accordée tout au long du parcours.
- Annoncer la décision avec bienveillance, sans blâme : « ce n'est pas le bon moment », reconnaître que la motivation était réelle.
- Expliquer la réalité de l'engagement (permanences hebdomadaires, fonction, réunions, assemblée générale).
- Mentionner que le cas n'est pas isolé : des familles monoparentales pour qui tenir l'engagement a été très difficile (« nous ne voulons pas que vous viviez ça »).
- Orienter vers des crèches associatives **non parentales** du secteur. **Croiser les avis internes avant de citer une structure** : ne pas conseiller une structure que `{{direction.prenom}}` ou l'équipe déconseille.
- Proposer que `{{direction.prenom}}` reste disponible pour en parler de vive voix.
- Formatage : sauts de ligne entre paragraphes pour la lisibilité (mail plus long que les 3 à 4 phrases standard).
- **Ne pas mentionner les détails personnels sensibles** (incertitude sur la garde, séparation en cours) : rester sur l'engagement et la disponibilité.
- Airtable : `Etat` = `Non retenu` (pas `Désisté` : c'est la crèche qui refuse), effacer la date d'adaptation, `Prochaine action` = résumé et orientation.
- Libellé Gmail : `{{gmail.libelle_refus}}`.

## 5. Réponse à une famille qui réagit après un No Go

Quand la famille écrit après le No Go pour expliquer des circonstances (RDV 3 perturbé, contraintes personnelles), contester la décision ou poser des questions de fonctionnement :

- Ne PAS débattre point par point, ne pas revenir sur les circonstances évoquées, ne pas justifier la décision en détail.
- Rassurer explicitement : la décision ne repose pas sur le RDV 3 ni sur la prestation de la famille ce soir-là, ce n'est pas un jugement sur sa motivation.
- Répondre factuellement aux questions de fonctionnement posées (par exemple permanence hebdomadaire pour tous les parents) SANS laisser penser qu'un réexamen est possible.
- Garder la porte de sortie déjà proposée (`{{direction.prenom}}` disponible de vive voix).
- Calibrer le ton sur le fil (registre `{{style.adresse_familles}}`, signature du fil, pas de formules commerciales).
- Mettre à jour Airtable (`Prochaine action` = résumé de l'échange et réponse envoyée).
- Si la famille dit elle-même « je me doute que cela ne changera rien » : c'est une clôture, la réponse reste courte et humaine, sans rouvrir.

## Adaptation : 2 semaines calendaires = 10 jours ouvrés

- Répondre « 2 semaines calendaires = 10 jours ouvrés » quand une famille demande (jamais « 15 jours », ambigu).
- Progressivité type : semaine 1 = environ 1 h maximum de présence par jour, très progressif ; à partir de la semaine 2 on allonge, pour que le vendredi de la semaine 2 soit une journée « normale ».
- La date d'adaptation dans Airtable = début de l'adaptation (premier jour d'accueil).

## Après l'envoi (validé par la personne responsable)

- Vérifier le destinataire du message envoyé (`references/mails-tresorerie-et-verification-envois.md`).
- Mettre à jour Airtable (`Validé`, `RDV 3` ou `Non retenu`, `Prochaine action`) et les libellés (`{{gmail.libelle_candidats}}` pour les GO, `{{gmail.libelle_refus}}` pour les No Go, lus et hors boîte de réception : `references/labels-gmail.md`).

## Préparer un lot de familles

Pour N familles : traiter une famille à la fois. Pour chacune : lire le fil Gmail, calibrer le ton (tutoiement ou vouvoiement, salutation, signature exacte), rédiger le brouillon complet, noter les messages lus. Ne rien envoyer, ne pas toucher Airtable avant validation. Relire les brouillons avant de les soumettre à la personne responsable.


---

# Référence : recrutement-workflow/references/rangement-pj-recues.md

# Boucle « pièce jointe reçue, rangée, traces à jour »

Le tri des mails ne s'arrête pas aux brouillons : une famille qui envoie une pièce attend qu'elle soit rangée. Le dossier Drive est le **révélateur des pièces manquantes** : lister le dossier de la famille avant de conclure qu'un document est arrivé (« je les ai rangés » dans un ancien message envoyé n'est pas une preuve, c'est une intention).

## Séquence

1. **Lister le dossier de la famille** (`{{drive.dossier_familles}}`, promo en cours) et comparer avec ce que la fiche Airtable dit attendu. Un fil peut annoncer un certificat reçu qui est absent du dossier, ou une enquête annoncée comme envoyée qui n'existe pas.
2. **Télécharger la pièce jointe** depuis le message, puis la lire.
3. **Vérifier la nature du document AVANT de le nommer.** Un certificat scanné n'a pas de couche texte : le rendre en image et le regarder pour relever le titulaire, la date et la formulation (« apte à la vie en communauté »). C'est ce qui évite de ranger un document au mauvais nom (`references/verification-pieces-visuelle.md`).
4. **Déposer** dans le dossier de la famille, nom à la nomenclature du dossier : `TYPE - Titulaire - AAAA-MM-JJ.ext` (par exemple `CERTIF-MEDICAL - Léo Durand - AAAA-MM-JJ.pdf`).
5. **Relire le dossier** après dépôt : c'est la preuve du rangement.
6. **Mettre à jour le suivi de pièces** de l'enfant (statut et note avec la source : médecin et date), puis relire la plage (`references/gsheet-suivi-dossier.md`).
7. **Mettre à jour la fiche Airtable** : ajout daté dans `Prochaine action` (lire la valeur complète avant, une écriture remplace tout le champ), avec la source, le nom du fichier rangé et ce qui reste attendu.

## À ne pas oublier dans le rapport de tri

- Les tâches « famille » évidentes (brouillon de réponse) masquent les tâches « dossier » (rangement, suivi, Airtable). Les deux se livrent dans le même rapport.
- Un mail d'information avec pièce jointe (projet d'accueil individualisé d'un enfant, compte rendu d'assemblée, planning) n'appelle pas de réponse mais peut appeler une action d'agenda ou un classement : vérifier le calendrier avant de classer en « rien à faire ».
- Les relances du quotidien côté parents (sondage de permanences, assemblée générale obligatoire) se traitent en même temps : lister l'agenda de la fenêtre avant de proposer les créneaux de permanence, pour ne pas proposer un jour déjà pris.


---

# Référence : recrutement-workflow/references/rdv2bis-observation-equipe.md

# RDV 2 bis / observation avant confirmation : famille et équipe

Cas : famille déjà passée par les RDV 1, 2 et 3 (accord de principe après le RDV 3, `Etat` = `RDV 3` ou `Validé`) qui revient pour une observation à la crèche avant la confirmation officielle ou l'adaptation. Parfois appelée « RDV 2 bis ».

## Mail de confirmation à la famille (depuis `{{emails.recrutement}}`)

Reprendre les éléments pratiques du modèle `{{modeles.confirmation_rdv2}}` de la table des modèles (`{{airtable.table_templates}}`) :

- le créneau d'observation, l'adresse `{{creche.adresse}}` et le téléphone `{{creche.telephone}}` ;
- les consignes pratiques d'arrivée et de déroulé, telles qu'elles figurent dans le modèle : ne pas les recopier de mémoire.

**Adapter** : supprimer les références au processus de recrutement (pas de « gardez vos questions pour le RDV 3 », pas de « envoyez-moi un mail pour dire si vous continuez ») : la famille est déjà au-delà de ces étapes. Ton calqué sur le fil (registre `{{style.adresse_familles}}`), signature `{{responsable.signature}}`.

## Événement d'agenda

Observation confirmée : créer l'événement dans l'agenda partagé du recrutement (`{{calendrier.id}}`), jamais dans l'agenda principal. Titre au format de `references/nomenclature-familles.md`. Vérifier l'absence de conflit avant et après création.

## Information de l'équipe : mail à `{{direction.prenom}}`

- Destinataire : `{{direction.prenom}}` (`{{direction.fonction}}`), depuis l'adresse de `{{responsable.prenom}}` (échange interne, pas depuis l'alias recrutement).
- Appeler la famille **« team [prénom de l'enfant] »**, jamais par le nom de famille.
- Rappeler le cadre : accord de principe acquis et **pourquoi ce RDV 2 bis** (par exemple parce que `{{direction.prenom}}` avait demandé la présence d'un parent précis au RDV 2).
- Contexte utile : recommandation éventuelle, professions, mode de garde actuel, entrée visée, lien vers la fiche Airtable.
- Pour un membre de l'équipe sans adresse mail connue, ne jamais inventer une adresse : demander l'adresse ou passer par `{{direction.prenom}}`.

## Libellés Gmail : mail famille arrivé sur l'adresse personnelle

Une famille qui écrit à `{{responsable.email}}` (et non à `{{emails.recrutement}}`) n'est pas libellée automatiquement. Après traitement, ajouter `{{gmail.libelle_candidats}}` et `{{gmail.libelle_recrutement}}` au message reçu, et `{{gmail.libelle_candidats}}` au message de réponse envoyé, pour garder le fil cohérent (règle complète : `references/labels-gmail.md`).

## Mise à jour Airtable

Écrire `Prochaine action` et `Notes famille` en conservant l'existant (une écriture remplace tout le champ : relire la valeur courante, puis ajouter la nouvelle ligne datée).


---

# Référence : recrutement-workflow/references/recap-tresorerie-promo-courante.md

# Récap trésorerie : les familles pas encore accueillies, plus les pièces encore ouvertes

Un récap « adaptations à venir » préparé pour la vice-trésorerie (`{{emails.vice_tresorerie}}`, trésorerie `{{emails.tresorerie}}` en copie) ne doit décrire comme arrivées que des familles **pas encore accueillies**. Décrire comme arrivées des familles déjà intégrées ou en adaptation, ou de l'ancienne promo, est l'erreur à éviter.

## Cadence : mensuelle, et RAS plutôt que silence

Le point part **tous les mois**, même quand il n'y a rien : dans ce cas il dit simplement **RAS**. Un mois sans rien écrire se lit comme un oubli, pas comme une absence de sujet. Pour tout ce qui touche aux virements, mettre les deux alias dans la boucle.

## Les deux parties du récap

1. **Les arrivées** : familles **pas encore accueillies**. Filtrer sur le champ `Année cible` de la promo en cours de recrutement, pas sur la base entière. Une famille de la promo précédente ne se cite que si **son adaptation n'a pas encore eu lieu**. Une date d'adaptation qui n'est pas tenable (observation jamais réservée, silence de la famille) ne se présente pas comme une arrivée.
2. **Les pièces trésorerie encore ouvertes** sur des enfants déjà présents (avis d'imposition, RIB, adhésion, garantie des clés, questionnaire CAF).

Avant d'écrire le mail, **afficher le tableau filtré et le relire** : un enfant `Intégré` ou `En adaptation` n'a rien à faire dans la partie arrivées. Et avant d'annoncer une pièce manquante, la chercher dans les mails de la vice-trésorerie : une pièce annoncée manquante peut être reçue depuis des semaines.

## Technique Airtable

Table `Familles` (`{{airtable.table_familles}}` de la base `{{airtable.base_id}}`, et non une autre base de l'organisation).

- **`Année cible` est un `multipleSelects` : la valeur est une LISTE**, y compris pour une seule année. Pour compter ou filtrer, normaliser d'abord (joindre les valeurs en une chaîne) ; un comptage direct sur les listes échoue. Dans une formule, tester l'appartenance (`FIND('AAAA-AAAA', ARRAYJOIN({Année cible}))`).
- Une famille peut porter **deux années** (par exemple l'année précédente et l'année en cours), et certaines ont une `Année cible` vide : les compter à part, ne pas les jeter.
- Doublons fréquents laissés dans la base (même famille en `Prospect` et en `RDV 2` sous deux orthographes). Les signaler à la personne responsable, **ne pas fusionner** sans son accord.

## Ce que la vice-trésorerie attend

Par mail, dès que c'est confirmé : avis d'imposition de chaque parent, RIB, premier jour d'adaptation et tout changement de date. Détail, calendrier et règles fiscales : `references/contraintes-vice-tresorerie.md`. Un récap sans date n'a d'intérêt que s'il annonce les dossiers à ouvrir.


---

# Référence : recrutement-workflow/references/relance-famille.md

# Relance famille : mail dans le fil Gmail

## Objectif

Après l'archivage d'un dossier famille, certains documents peuvent être manquants (mentionnés « en cours » par la famille). Prévoir une relance environ 5 jours plus tard : vérifier si les documents sont arrivés, puis relancer si besoin.

## Procédure

1. Chercher les nouveaux mails de la famille depuis la dernière date (les deux adresses parents) et lister les pièces jointes reçues.
2. Comparer avec la liste des documents manquants.
3. Si tout est reçu : mettre à jour Airtable et informer la personne responsable.
4. S'il manque encore quelque chose : rédiger la relance, la présenter dans la conversation et créer le brouillon dans le fil. Elle ne part qu'après l'accord explicite (« envoie ») de la personne responsable. Mettre à jour Airtable après l'envoi.

La règle du brouillon d'abord s'applique aussi aux relances : une relance prévue à une date est présentée avec son brouillon à cette date, elle ne part jamais seule.

## Avant de conclure « la famille n'a pas envoyé les pièces »

Vérifier si un gros PDF reçu ne regroupe pas plusieurs pièces : lire chaque page scannée en repérant les titres (bulletin d'adhésion, convention d'entrée, remise des clés, droit à l'image, personnes autorisées, autorisation de sortie, administration médicamenteuse, intervention médicale d'urgence, fiche de renseignements médicaux, puis bulletin n° 3, honorabilité, aptitude, avis de situation, RIB). C'est ce qu'il faut faire avant toute relance : s'assurer que les pièces ne sont pas déjà dans le dossier scanné (`references/ocr-phone-photos.md`).

## Ton par type de relation

Les exemples ci-dessous utilisent le tutoiement ; adapter au registre du fil (`{{style.adresse_familles}}` par défaut, et celui que la famille utilise dans ses mails).

### Première relance douce (dossier envoyé mais pas retourné depuis 3 à 4 semaines)

Pas de date limite, pas de mention d'autres familles. Un simple rappel léger.

```
Bonjour [Prénom],

Je reviens vers toi pour le dossier d'inscription de [Enfant]. Tu as pu avancer dessus ? Avec l'adaptation calée au [date], il me faudrait un retour d'ici fin [mois] pour que tout soit en ordre.

Dis-moi où tu en es,

[signature]
```

### Relance avec date limite (première relance sans réponse, dossier urgent)

Ton plus ferme, mention d'autres familles, date limite explicite.

```
Bonjour [Prénom],

Je me permets de revenir vers toi car je n'ai toujours pas eu de retour sur le dossier d'inscription de [Enfant]. On arrive fin [mois] et j'ai d'autres familles en attente qui aimeraient sécuriser leur place pour la rentrée.

Il me faut un retour complet avec le dossier d'ici [jour] prochain au plus tard pour que je puisse confirmer la place de [Enfant]. Sans nouvelles de ta part, je devrai libérer le créneau d'adaptation.

Dis-moi si certains documents te bloquent et on trouve une solution.

[signature]
```

### Relance avec pression de créneau concurrent (créneau d'adaptation disputé)

Quand une famille n'a pas retourné son dossier et qu'une autre famille convoite le même créneau d'adaptation :

- **Mentionner l'autre famille** explicitement : « j'ai une autre famille qui souhaite aussi une adaptation au [date] ».
- **Crédibiliser la concurrence** : « ils sont en train de finaliser leur dossier de leur côté ».
- **Date limite courte et ferme** : « sans retour ferme avec le dossier complet d'ici [jour], je devrai leur laisser la date ».
- **Laisser une porte de sortie** : « dis-moi si certains documents te bloquent et on trouve une solution ».
- **Ton** : factuel, pas menaçant. La famille doit comprendre que la place n'est pas garantie, sans agressivité.

```
Bonjour [Prénom],

Je reviens vers toi pour le dossier d'inscription de [Enfant]. J'ai une autre famille qui souhaite aussi une adaptation au [date], et ils sont en train de finaliser leur dossier de leur côté.

Sans retour ferme avec le dossier complet d'ici [jour], je devrai leur laisser la date du [date]. Dis-moi si certains documents te bloquent et on trouve une solution.

[signature]
```

### Relance gentille demandée explicitement

Quand la personne demande une « petite relance gentille » (famille qui a déjà tout signé mais dont des pièces sont en attente, délai encore large), réchauffer le ton : un brouillon factuel « un peu froid » sera corrigé.

- **Saluer les deux parents par leur prénom** : « Bonjour [Parent 1], bonjour [Parent 2], » (pas juste « Bonjour, »).
- **Référence à la saison ou aux vacances** : « J'espère que vous avez passé de bonnes vacances :) ».
- **Un smiley** `:)` ponctuel, quand la personne le demande.
- **Pas de date limite menaçante** : « ce serait bien de tout recevoir d'ici la fin du mois » (douce, pas « il me faut absolument »).
- **Porte de sortie** : « Dites-moi si quelque chose vous bloque, on trouvera une solution ».
- Registre « vous » collectif si le dernier mail de la personne l'utilise ; garder la signature du fil.

```
Bonjour [Parent 1], bonjour [Parent 2],

J'espère que vous avez passé de bonnes vacances :) Un petit point sur le dossier de [Enfant] avant son arrivée : il nous manque encore les documents complémentaires (casiers judiciaires, attestations, certificats médicaux, carnet de vaccination, avis d'imposition, RIB, virements et questionnaire CAF).

L'adaptation du [date] approche, ce serait bien de tout recevoir d'ici la fin du mois pour préparer sereinement son arrivée. Dites-moi si quelque chose vous bloque, on trouvera une solution.

À bientôt,
[signature]
```

### Famille proactive et chaleureuse

Le fil utilise « tu », les formules sont chaleureuses :

```
Bonjour [Parent 1], bonjour [Parent 2],

J'espère que vous allez bien ! Pas de stress du tout pour les documents restants, je sais que vous êtes sur le coup.

Juste un petit mot pour savoir si vous avez réussi à récupérer les attestations d'honorabilité et les certificats médicaux depuis notre dernier échange ? Et les virements, tout s'est bien passé ?

Tenez-moi au courant quand vous avez tout, et on finalise le dossier sereinement.

Belle journée,
[signature]
```

### Famille formelle

```
Bonjour [Prénom Parent 1] et [Prénom Parent 2],

Je fais suite à notre échange du [date] concernant le dossier d'inscription de [Enfant].

Auriez-vous une mise à jour sur les documents qui étaient en cours : attestations d'honorabilité, certificats médicaux et virements ? Tenez-moi au courant dès que vous avez ces éléments.

Bien à vous,
[signature]
```

## Règles de composition

- **Pas de listes à puces** dans le corps des mails (tout en paragraphes naturels), sauf la liste des trois étapes du modèle de premier contact.
- **Tutoiement** si le fil tutoie, vouvoiement sinon.
- **Signature cohérente** avec le fil : `{{responsable.signature}}` pour les fils familiers, version formelle pour les fils formels.
- **Pas d'excuses** si la relance est légitime : juste un suivi naturel.
- **Rassurer** si la famille s'est excusée du délai : « pas de stress, je sais que vous êtes sur le coup ».

## Envoi dans le fil : contrôles techniques

- Une réponse se rattache au fil existant (même fil Gmail, références du dernier message de la famille), avec l'objet du fil.
- **Les adresses d'expéditeur et de destinataires restent en caractères simples** (pas d'accent dans un nom d'affichage) : un nom d'affichage accentué peut faire changer silencieusement l'expéditeur vers le compte principal ou faire refuser une copie. Une adresse seule, sans nom d'affichage, est sûre.
- **Vérifier l'expéditeur réel et les destinataires après envoi** (`references/mails-tresorerie-et-verification-envois.md`).
- Poser le libellé `{{gmail.libelle_candidats}}` aussi sur le message envoyé (`references/labels-gmail.md`).


---

# Référence : recrutement-workflow/references/tableau-effectifs.md

# Tableau des effectifs et fiche contacts (Google Sheets partagé avec les familles)

Opération annuelle (rentrée) : un parent prépare le tableau « Fiche Contacts » de l'année, et la personne responsable du recrutement le complète avec les contacts des nouvelles familles dont l'entrée est confirmée. Capacité de la crèche : `{{creche.capacite}}` places. Un seul et même document : la fiche contacts de l'année est le tableau des effectifs.

## Le fichier

- **Google Sheets** « Fiche Contacts » de la promo en cours (`{{drive.fiche_contacts}}`), feuille unique.
- **7 colonnes** : A Enfant (prénom en MAJUSCULES, saut de ligne, date de naissance `JJ/MM/AAAA`, dans la même cellule), B Fonction, C Contact fonction, D Parents (un par ligne), E Téléphones (un par ligne), F Adresses mail (une par ligne), G PETIT/GRAND.
- Le tableau contient les enfants déjà à la crèche avec leurs rôles associatifs (vice-trésorerie, secrétariat, RH, recrutement, etc.). Les nouvelles familles n'ont pas encore de fonction : laisser B et C **vides** (rôles attribués en assemblée générale).

## Source de vérité : Airtable

- Table `Familles` (`{{airtable.table_familles}}`). **`Etat` = `Validé`** = entrée confirmée pour l'année cible. Les familles `Validé` dont `Année cible` contient la promo en cours sont celles à ajouter.
- Ne PAS ajouter : les familles `En adaptation` ou `Intégré` déjà présentes dans le tableau, ni les enfants `Intégré` dont l'année cible ne couvre pas la promo en cours (sortis). Vérifier l'`Année cible` avant d'ajouter.
- Le dossier de chaque famille `Validé` est dans le champ `Dossier Drive` de la fiche : lister son contenu pour chercher les informations manquantes.

## Méthode

1. **Lire la feuille** (valeurs affichées) et repérer la dernière ligne non vide : on écrit à la suite, sans écraser les lignes existantes.
2. **Lister les familles à ajouter** dans Airtable selon les critères ci-dessus.
3. **Écrire les nouvelles lignes** en **mode texte brut** (jamais d'interprétation automatique : une date `JJ/MM/AAAA` serait transformée en date et casserait le format texte multiligne). Un saut de ligne dans la valeur est un vrai saut de ligne dans la cellule. Les dates de naissance, au format ISO dans Airtable, s'écrivent `JJ/MM/AAAA` dans le tableau.
4. **Relire la plage écrite** pour vérifier.

## Colonne PETIT/GRAND : se calcule sur la date de naissance

Airtable a trois choix de `Catégorie` (Grand, Petit, Tout-petit) ; le tableau n'a que PETIT et GRAND (Grand devient GRAND ; Petit et Tout-petit deviennent PETIT). **Mais la colonne ne se recopie pas du champ `Catégorie`** : ce champ n'est pas recalé au changement d'année scolaire, donc recopié il donne un PETIT/GRAND faux pour toute la promo en cours.

Règle qui tient : PETIT/GRAND se calcule sur `Date de naissance`. **Grand = né en (année de début de l'année scolaire moins 2)**. Méthode complète, filtres de comptage et pièges (doublon d'une même famille, `Suspendu`, `Validé` non entré, année cible incomplète) : `references/effectif-petits-grands.md`.

## Pièges

- **Téléphones compacts dans Airtable** (`0600000000`) : les formater `06 00 00 00 00`, comme les lignes existantes.
- **Trous dans Airtable** (téléphone ou mail d'un parent manquant, parent 2 jamais renseigné quand le bulletin est rempli par un seul parent) : vérifier chaque famille `Validé` champ par champ (2 parents, 2 téléphones, 2 mails, naissance), laisser la cellule partiellement vide (le téléphone seul sur la première ligne), signaler les trous à la personne responsable. Ne pas bloquer le remplissage sur les trous.
- **Téléphone introuvable** : épuiser les sources dans l'ordre : Airtable, puis le bulletin d'adhésion (dossier Drive de la famille ; les scans manuscrits sont souvent illisibles en reconnaissance de texte, les lire en image), puis Gmail (signatures des échanges).
- **Informations manquantes** : les demander dans le mail en cours à la famille, jamais dans un mail séparé. Chercher d'abord dans Gmail (signatures des échanges de recrutement).
- **Bulletin d'adhésion scanné illisible** : ne pas insister, noter le trou et demander.
- Ne pas recopier de données de contact dans un rapport au-delà de ce que le tableau exige.


---

# Référence : recrutement-workflow/references/triage-inbox-general.md

# Scan complet « traite les mails du recrutement » (libellé et boîte de réception)

Le libellé `{{gmail.libelle_recrutement}}` ne capture pas tout : les familles répondent souvent à l'adresse personnelle ou dans de nouveaux fils sans libellé. Le compteur de non lus du libellé est le signal le plus faible qui soit : il peut afficher un seul non lu alors que plusieurs fils distincts attendent une réponse. **Ne jamais conclure « rien à faire » sur la base du libellé seul.**

Ce fichier ne couvre que le recrutement. Les mails sans rapport avec le recrutement (personnel, newsletters hors crèche) ne se traitent pas ici.

## Séquence

1. Lister les messages récents du libellé `{{gmail.libelle_recrutement}}` (les plus récents d'abord ; le nombre total estimé dépasse ce que la liste renvoie).
2. Lister les non lus du libellé : repérer les mails du jour, sans s'y limiter.
3. Lister les mails de la **boîte de réception des 14 derniers jours** : **c'est là que sont les vrais signaux**. Filtrer sur le domaine de la crèche et sur les noms de familles connues.
4. Lire les en-têtes (expéditeur, destinataires, objet, date, libellés) de l'ensemble, puis trier chronologiquement.
5. Lire les fils retenus (derniers messages d'abord, corps raccourci : ne pas lire un fil entier message par message).
6. Croiser avec Airtable (`Etat` et `Prochaine action`) avant de proposer une action.
7. Traiter les pièces reçues dans les fils trouvés (rangement Drive, suivi, Airtable) : `references/rangement-pj-recues.md`. Un fil « déjà répondu » peut quand même laisser une pièce non rangée.

Le point chaud est souvent un fil **déjà lu** (relance à faire) et pas le non lu du jour.

### Le signal le plus rentable : grouper par fil et garder les fils dont le dernier message est entrant

Plutôt que de juger chaque message, regrouper les en-têtes par fil et ne retenir que les fils dont le **dernier message n'est pas un message envoyé** : tout le reste est déjà répondu. Ce filtre élimine l'essentiel des faux positifs (newsletters, autres domaines) et évite de lire une quarantaine de fils pour rien.

Compléter par les non lus du libellé et par les messages envoyés des 14 derniers jours : ils montrent ce qui a déjà été traité **hors du fil d'origine**, ce qui explique un « dernier message entrant » resté sans réponse dans son fil. Les lister avant de rédiger un brouillon, sinon on repropose une réponse déjà envoyée le matin même sous un autre objet.

## Non lu ne veut pas dire à traiter, et les mails internes sont des tâches

Un flag « non lu » reste collé à des mails déjà traités qu'on n'a jamais repassés en lu.

- **Avant de rédiger quoi que ce soit**, lire la **dernière note datée** de `Prochaine action` sur la fiche Airtable : elle est souvent plus à jour que la lecture du fil. Le fil sert à confirmer qu'aucun message envoyé postérieur ne manque, pas à reconstituer l'historique.
- **Les mails de la vice-trésorerie (`{{emails.vice_tresorerie}}`) arrivent dans la boîte du recrutement et contiennent des demandes adressées à `{{responsable.prenom}}`** : date d'adaptation d'un enfant (pour calculer le tarif), foyer fiscal d'une famille, pièce manquante. Ce ne sont pas des newsletters : ce sont des tâches du tri, rapportées avec un brouillon de réponse interne (registre tutoiement, « Hello », 3 lignes).
- **Quand la trésorerie a déjà répondu elle-même à la famille dans le fil**, il n'y a rien à ajouter : le dire en une ligne dans le rapport, ne pas renvoyer un accusé par-dessus.
- **Attention au sens du message** : la trésorerie écrit souvent **à la famille** avec `{{emails.recrutement}}` en Cc. Ces messages arrivent comme « dernier message entrant » dans le libellé et ressemblent à des tâches : vérifier le destinataire avant de conclure. Ce qui reste pour nous est uniquement ce qui est adressé explicitement à `{{responsable.prenom}}`, et sa réponse part souvent dans un **fil distinct au nouvel objet** : chercher ce message envoyé avant de proposer un brouillon interne.
- **Une date d'adaptation absente de l'agenda n'est pas une donnée à déduire** : si ni la fiche, ni le fil, ni l'agenda ne tranchent (contrat à une date, mail de la famille à une autre), en faire une question explicite dans le brouillon interne, jamais la choisir soi-même.

## Quand le scan par libellé ne donne rien

1. Lister la boîte de réception des 10 à 14 derniers jours.
2. Lire les en-têtes et filtrer sur : domaine de la crèche, noms de familles connues, mots « recrutement », « secrétariat », nom de la crèche dans l'expéditeur et l'objet.
3. Pour chaque mail de famille trouvé, avant de rédiger : vérifier les messages envoyés du fil postérieurs au mail (= déjà répondu) et le dossier Drive (les pièces annoncées y sont-elles ?).
4. Newsletters de parents (menu de la semaine de `{{emails.cuisine}}`, calendrier du secrétariat `{{emails.secretariat}}`) : information, pas d'action. Marquer lu, extraire ce qui sert (fermetures : `references/calendrier-creche.md`).
5. Accusés de réception sans question : marquer lu, pas de réponse.

## Nettoyage de la boîte de réception : ranger les mails traités

Commande type : « déplace les mails traités dans Candidats pour nettoyer ma boîte ». Règle complète : `references/labels-gmail.md`.

1. Lister les messages portant `{{gmail.libelle_recrutement}}` ET encore dans la boîte de réception (ne pas filtrer sur non lu : un mail traité est souvent déjà lu).
2. Pour chaque message, **analyser le fil avant d'archiver** (jamais en aveugle) :
   - dernier message = envoyé et postérieur au mail de la famille : traité ;
   - dernier message = entrant sans envoi après : **PAS traité**, laisser dans la boîte de réception et le signaler.
3. Archiver : ajouter le libellé de destination, retirer de la boîte de réception, garder le libellé parent.
4. Destination selon la fiche Airtable :
   - famille active, `Validé` ou `En adaptation` : `{{gmail.libelle_candidats}}` ;
   - `Non retenu` ou `Désisté`, fil clos : `{{gmail.libelle_refus}}`, jamais `{{gmail.libelle_candidats}}` ;
   - prospect sans RDV 1 (« pas encore de créneau RDV 1 ») : archiver en gardant `{{gmail.libelle_recrutement}}` seul (sauf demande explicite de rangement du lot, voir `references/labels-gmail.md`) ;
   - non-famille (candidature d'alternance ou de stage) : archiver en gardant `{{gmail.libelle_recrutement}}` seul.
5. Vérifier : relister libellé et boîte de réception, il ne doit rester que les mails volontairement laissés.

**Le compteur de non lus est aussi incomplet** : l'index du libellé se rafraîchit au fil des écritures. Relister les non lus du libellé après chaque série de modifications, et ne conclure « plus rien à traiter » que sur cette relecture. Marquer lus les messages entrants du fil qu'on vient de traiter dans le même mouvement, sinon ils ressortent à la session suivante et passent pour de nouvelles relances.

## Piège : « En attente réponse » dans Airtable peut être périmé

La fiche peut dire « en attente de réponse » alors que la famille a DÉJÀ répondu et attend NOTRE réponse. Une note datée n'est pas l'état actuel : vérifier toujours le dernier message du fil. Boîte de réception de la famille sans message envoyé postérieur = c'est nous qui devons répondre. Voir aussi `references/pipeline-scan.md` (« la personne pense avoir déjà répondu »).

## Ancienne famille ou famille hors pipeline : lire la DEMANDE, pas l'expéditeur

Un mail d'une famille déjà connue (ancienne famille, désistée) peut ne PAS être une demande d'inscription : par exemple une demande de **stage d'observation** ou d'alternance. Même traitement qu'une candidature d'alternance : hors périmètre du recrutement des familles, ne pas créer ni rouvrir de fiche famille.

**Ne rien envoyer spontanément** : le transfert à `{{direction.prenom}}` n'est pas un réflexe automatique. Signaler la demande dans le rapport de tri, proposer le brouillon, attendre la consigne : une demande de stage ou d'alternance peut volontairement rester sans suite.

Avant d'ouvrir une recherche Airtable par nom de famille, lire le corps du mail. Une entrée existante ne prouve pas que la demande porte encore sur une place.

## Désistement : clôturer, pas retenir

Quand une famille décline après plusieurs échanges (par exemple parce que les heures de permanence sont incompatibles avec deux emplois à temps plein) :

- Réponse **courte** : accuser réception, remercier de la franchise, **ne rien re-proposer** (pas de « on en reparle au printemps », pas de relance différée).
- Une seule ligne de porte ouverte (« la porte de {{creche.nom_court}} vous restera ouverte si la situation évolue »), pas plus.
- Ne pas plaider la crèche ni reformuler les avantages : la décision est mûre et argumentée, la contester abîme la relation.
- Airtable : `Etat` = `Désisté`, `Motif clôture`, `Date de sortie` et note datée, puis archiver le fil vers `{{gmail.libelle_refus}}` (fil clos, jamais `{{gmail.libelle_candidats}}`, sauf si la personne nomme une autre destination).

## Document attendu d'une famille : vérifier l'absence avant de relancer

Quand un dossier est incomplet, vérifier par une requête dédiée que rien n'est arrivé depuis le dernier échange déclaré (messages de la famille depuis quelques jours). Une relance appuyée sur la seule lecture du dernier fil peut affirmer à tort qu'une pièce manque.

Ton de ces relances : rappeler l'échéance concrète (date d'adaptation), offrir une porte de sortie opérationnelle (« envoyez-les ce week-end, sinon on les récupère lundi matin à la crèche »), et rappeler la date et l'heure déjà calées.

## Piège : un mail qui présuppose un événement passé

La personne peut demander un mail « pour savoir comment s'est passé X » alors que X n'a pas encore eu lieu (par exemple une observation calée la semaine suivante). Envoyer ce mail annoncerait un événement inexistant.

Triple contrôle avant tout brouillon de type « comment s'est passé… » ou « suite à votre visite » :

1. dernier message du fil (qui a confirmé quoi, et à quelle date) ;
2. événement d'agenda (sur la fenêtre, tous agendas) ;
3. `Etat` et `Prochaine action` de la fiche Airtable.

Si l'événement est à venir : le dire en une ligne en tête de réponse, avec la date réelle, puis livrer un brouillon reformulé qui reste utile (confirmer que la date tient et demander où en est la famille pour la date d'entrée). Ne jamais rédiger un brouillon « événement passé » sans ce contrôle.

## Prospect entrant : créer la fiche en même temps que le brouillon

Quand un premier mail de famille arrive sur `{{emails.recrutement}}`, la fiche Airtable est créée **dans la même session** que le brouillon, pas après l'envoi (table `Familles`, `{{airtable.table_familles}}`).

Rechercher d'abord (nom de famille **et** adresse du parent) ; si zéro résultat, créer. Une formule de recherche : `OR(FIND('durand',LOWER({Nom de famille})),FIND('durand',LOWER({Email Parent 1})))`. Pour un tri, il est parfois plus simple de lire toute la table (lecture paginée) puis de filtrer sur `Nom de famille`, `Enfant` et `Email Parent 1`, ce qui donne aussi `Parent 1`, `Parent 2` et `Email Parent 2`.

Gabarit des fiches « futurs parents, entrée dans plus de 12 mois » (reprendre une fiche récente comme modèle) :

- `Enfant` = `À renseigner (<Nom de famille>)`, `Nom de famille` = nom(s), `Parent 1` et `Email Parent 1` depuis l'expéditeur du mail ;
- `Etat` = `Prospect`, `Source` = `Contact direct`, `Année cible` = la promo visée, **en liste** (`multipleSelects`) ;
- `Notes famille` = `## Contexte` puis date de la demande, composition de la famille, entrée souhaitée, demande précise ;
- `Prochaine action` = note **datée** `[JJ/MM]` : demande reçue, état du brouillon (« brouillon présenté, en attente d'accord » tant qu'il n'est pas parti).

Le mail reste non lu et sans libellé `{{gmail.libelle_candidats}}` jusqu'à l'envoi : ne pas le marquer lu pour « avoir traité ». `Prochaine action` est un long texte : une écriture **remplace tout**. Toujours lire la fiche, concaténer `ancienne valeur + " | " + note datée`, écrire, puis relire le champ pour vérifier l'ajout.

### Premier contact : le modèle, l'objet, les pièces jointes

- **Objet vague** (« Info ») ou **vide** : répondre avec l'objet du modèle `{{modeles.premier_contact}}` (`{{creche.nom}} : informations et processus de recrutement`), jamais `Re: Info`. Un objet explicite aide aussi à retrouver le fil. Le fil garde son regroupement.
- **Reprendre le modèle VERBATIM**, pas une reformulation : sa liste à puces des trois étapes, la mention d'âge minimum et de méthode pédagogique, la demande d'informations, le lien du dépliant. Ne changer que les éléments **datés** (promo visée, absence de créneau RDV 1) et la salutation. Réécrire en prose « équivalente » est un refus, même si le fond est bon. Quand le brouillon est présenté, dire explicitement ce qui a été adapté (« texte du modèle, seules les deux mentions datées sont changées »).
- **Vérifier l'agenda avant d'écrire** : si aucune session de RDV 1 n'est programmée dans les 6 prochaines semaines, remplacer la phrase du modèle sur le prochain RDV 1 par « aucune session n'est programmée à ce jour, je vous préviens dès qu'un créneau est fixé ». Rester cohérent avec la formulation déjà utilisée dans les autres fiches.
- **La visite demandée n'est pas le RDV 1.** Beaucoup de familles demandent « visiter la crèche » : la visite correspond au **RDV 2 d'observation** (1 h, les deux parents avec l'enfant) et vient donc **après la naissance** pour des futurs parents. Le dire dans le corps du mail, sans en faire une option séparée ni promettre une visite.
- **Joindre les 2 PDF réels** (dépliant `{{drive.depliant}}` et projet pédagogique `{{drive.projet_pedagogique}}`), pas seulement le lien Drive : au premier contact, le projet pédagogique se joint en pièce jointe. **Nommer les pièces jointes avec leur nom Drive**, pas un nom de téléchargement technique. Relire le brouillon : les deux pièces jointes doivent apparaître, avec leur nom et leur taille.
- Un premier contact est rattaché au fil d'origine ; un prospect sans RDV 1 garde le seul libellé `{{gmail.libelle_recrutement}}` : le poser sur le message envoyé (pas `{{gmail.libelle_candidats}}`) et marquer lu le mail de la famille.

### Salutation et ton

- Salutation des familles : « Bonjour <Prénom Parent 1>, bonjour <Prénom Parent 2>, », les deux prénoms dans l'ordre de la fiche. Le modèle de premier contact garde sa salutation d'origine ; la même formule vaut pour un tiers (syndic, prestataire, référent technique).
- Ton « un peu plus cordial et sympa sur tous les mails », pas seulement les réponses délicates : ouvertures chaleureuses (« Merci beaucoup pour votre message »), contraintes adoucies (« je comprends que ce serait plus simple pour vous », « toutes mes excuses de ne pas pouvoir aller plus vite »), clôtures ouvertes (« dites-moi si vous avez la moindre question »). Garder le vouvoiement du fil quand la famille est nouvelle ou que le fil a toujours vouvoyé.
- Ce qui ne change pas : la contrainte factuelle (document requis, délai, règle) reste énoncée clairement.

## Répondre à un mail sans objet ou sans identifiant de message

- **Objet vide** (fréquent depuis un mobile) : le fil apparaît sans titre. Répondre avec un objet explicite (`Re: Dossier d'inscription <Enfant>`), le fil garde son regroupement.
- **Identifiant de message absent** de l'affichage complet (certains webmails) : reprendre les références du fil telles que Gmail les expose, sans les inventer.
- Après un envoi sur un fil de famille active (RDV 1 fait ou plus), poser `{{gmail.libelle_candidats}}` **aussi sur le message envoyé**.
- **Corps uniquement HTML** : un extrait en texte brut vide ne veut pas dire « mail sans contenu ». Lire le corps HTML (mails transactionnels, prospects, vérifications) avant de conclure.

## « Je vous confirme ensuite par mail » : l'accord de la famille appelle une confirmation de notre part

Inverse de la règle du dernier message entrant. Un message envoyé peut **proposer** un créneau de RDV 1 en se réservant la confirmation (« un créneau est disponible tel jour, est-ce que cela vous irait ? Je vous confirme ensuite par mail »). Si le dernier message du fil est l'**accord de la famille** (« ok pour ce jour »), il reste **notre confirmation à envoyer** : le fil s'arrête sur l'accord, rien n'est parti après.

Détection : dernier message = entrant de la famille ET message envoyé précédent contenant « je vous confirme » ou « je vous envoie la confirmation ». Le brouillon à livrer est alors une **confirmation** (lien de visioconférence `{{rdv.lien_visio}}`, créneau exact, « vous serez avec d'autres familles intéressées »), pas une relance. Vérifier avant tout qu'aucun message envoyé ne suit l'accord dans le fil, sinon c'est déjà fait.

### Ne pas supposer que l'événement d'agenda du RDV 1 existe

Le créneau de RDV 1 réservé par une famille **ne crée pas automatiquement l'événement d'agenda**. Après une confirmation de RDV 1, vérifier puis créer si absent :

- agenda du recrutement `{{calendrier.id}}`, jamais l'agenda principal ;
- titre au format de `references/nomenclature-familles.md`, **listant les familles présentes** : `RDV1 - Recrutement - Léo (Camille/Sami) + Inès (Julie/Marc)` ;
- créneau exact du RDV 1, dans le fuseau de la crèche (`{{creche.fuseau}}`) ;
- lien de visioconférence `{{rdv.lien_visio}}` **dans la description** (jamais dans le titre), avec le rappel des familles ;

### Une consigne enregistrée peut bloquer un envoi légitime, et une relance de la famille la périme

Exemple : la fiche porte « RDV 1 confirmé par la famille. Pas de mail de confirmation envoyé (consigne de `{{responsable.prenom}}`) ». La veille du RDV, la famille relance : « nous n'avons pas encore reçu de confirmation ou d'invitation, pouvez-vous nous dire si c'est confirmé ? ».

- Une note de consigne dans Airtable est un **état daté**, pas une règle permanente. Quand un message entrant change la situation, la consigne tombe : la décision remonte à la personne responsable **dans le rapport du jour**, avec le brouillon prêt. Ni envoi spontané, ni silence.
- Le rapport dit **pourquoi** le mail n'est pas parti (« ta consigne du JJ/MM était de ne pas l'envoyer ») et pose la question en une ligne, pour une réponse en un mot.
- Contrôle préalable obligatoire : relire le fil (chercher un message envoyé postérieur à l'accord) **et** l'agenda. L'absence de message envoyé est la preuve à citer, pas une déduction.

## « Demande confirmation à ceux qui ne m'ont pas encore confirmé »

Demande récurrente la veille d'un RDV 1. La réponse ne se construit pas de mémoire : elle se lit dans trois sources, famille par famille.

1. **Le message envoyé du fil de la famille** qui contient la proposition et l'accord de la famille. La confirmation peut être partie dans un **fil distinct au nouvel objet** (« Confirmation de votre RDV 1 ») : balayer les messages envoyés des 14 derniers jours par destinataire avant de conclure qu'une famille n'a pas été confirmée.
2. **`Date RDV 1` et `Etat`** (RDV 1) sur la fiche Airtable.
3. **Le dernier message entrant** du fil (relance éventuelle).

États à ne pas confondre : **confirmé** (accord de la famille et notre confirmation partie, rien à faire) ; **relancé sans réponse** (mail de confirmation à envoyer) ; **a décliné le créneau et attend une autre session** (PAS un « pas encore confirmé » : créneau à reprogrammer, décision de la personne responsable) ; **jamais répondu au modèle** (relance). Le rapport liste ces états explicitement, ce qui évite de relancer une famille déjà confirmée.

### La question « serez-vous deux ? » vient du champ `Parent 2`, jamais d'une supposition

Un RDV 1 exige la présence des deux parents. Avant de poser la question, lire `Parent 1`, `Parent 2`, `Email Parent 1` et `Email Parent 2` sur la fiche. Deux parents renseignés : question directe (« Confirmez-vous que vous serez bien tous les deux présents ? »). `Parent 2` absent : **ne pas présumer d'une famille monoparentale**, reprendre la formulation conditionnelle du modèle (« si vous êtes deux parents, la présence des deux est obligatoire pour ce premier rendez-vous »). Le destinataire ne porte que les adresses connues : `Email Parent 2` est souvent vide, écrire au Parent 1 et saluer les deux prénoms.

## Diffuser un document administratif à un périmètre de familles

Demande type : `{{direction.prenom}}` envoie une nouvelle version d'un formulaire de la crèche et demande de le transmettre aux nouvelles familles arrivées depuis une date. Méthode complète : `references/mails-diffusion-familles.md`. Rappels : périmètre défini dans Airtable par la date d'arrivée réelle, un mail par famille, pas de doublon avec la famille qui a demandé le document, pièce rangée dans le Drive, relecture de chaque mail envoyé, trace dans Airtable.

## Précaution sur les identifiants

Ne jamais tronquer un identifiant pour l'affichage puis le réutiliser : un identifiant de fil tronqué est introuvable. Garder les valeurs complètes dans les données de travail et ne tronquer qu'à l'affichage. Les en-têtes d'un message peuvent aussi être vides : prévoir une valeur par défaut avant de découper un texte.


---

# Référence : recrutement-workflow/references/verification-dossier-pitfalls.md

# Pièges de la vérification d'un dossier

## Charger la procédure avant toute analyse

Avant tout OCR ou analyse d'un dossier d'inscription, appliquer la procédure complète de vérification (skill `verification-dossier` : checklist, lecture des pièces, rapport de conformité, mise à jour du suivi). Un champ Airtable manquant se demande **dans le mail en cours**, jamais dans un mail séparé.

## Questionnaire CAF : fichier Excel dans le Drive, pas un tableur Google natif

Les familles remplissent le questionnaire de l'enquête CAF (`{{drive.questionnaire_modele}}` est le modèle) dans un fichier Excel déposé dans leur dossier Drive, souvent ouvert en ligne. L'interface de tableur Google refuse de lire certains fichiers Excel non convertis (erreur « le document ne doit pas être un fichier Office »).

- Vérification : télécharger le fichier depuis le Drive et le lire comme un fichier Excel, ou le convertir en tableur Google avant lecture.
- Contrôler les cellules attendues : allocation CAF (oui ou non), matricule allocataire, régime, date de naissance de l'enfant, code postal. Ne pas recopier le matricule dans un rapport ou une note.

## Lecture de texte sur capture d'écran

Quand une pièce ou une capture n'est lisible que par reconnaissance de caractères, appliquer `references/ocr-phone-photos.md`. Lire l'image elle-même reste le contrôle de référence.

## Dépôt dans le Drive : vérifier le résultat

Un dépôt de fichier dans le Drive peut échouer sans erreur visible (aucun identifiant de fichier renvoyé). Après tout dépôt, **relister le dossier** et vérifier que le fichier y est, au bon nom, dans le bon dossier (`TYPE - Titulaire - AAAA-MM-JJ.ext`).


---

# Référence : recrutement-workflow/references/verification-pieces-visuelle.md

# Vérifier une pièce de dossier : ce que l'extraction texte ne voit pas

À appliquer avant toute phrase du type « il manque X » ou « ce document n'est pas signé ». Un audit mené en requêtes textuelles seules a déjà déclaré manquantes des pièces présentes et non signée une pièce signée.

## Les mécanismes de remplissage d'un dossier d'inscription

Un même dossier peut être rempli de plusieurs façons, et chacune demande un test différent.

| Mécanisme | Détection | Contenu lisible ? |
|---|---|---|
| Texte saisi au clavier (annotations de formulaire) | Les annotations de page de type texte libre | Oui, la valeur saisie est lisible |
| Tampons image | Les annotations de page de type tampon | Non, lecture de l'image requise |
| Scan raster pur | Aucun texte, une image plein cadre, aucune annotation | Non, lecture de l'image requise |
| Signature manuscrite | **Dessin vectoriel** (pas une annotation) | Non par extraction texte, visible au rendu |

**Piège : la présence d'images sur une page ne prouve rien.** Les pages du modèle vierge peuvent déjà contenir des images (résidus d'un logiciel de bureautique), donc « il y a des images sur les pages formulaire » ne prouve pas qu'un dossier est rempli. Le bon discriminant pour une saisie est le nombre d'annotations de la page, et pour une signature le nombre de dessins comparé au modèle vierge.

## Règle dure

Avant d'écrire « manquant » ou « non signé » :

1. **Compter les annotations par page**, avec leur type et leur position, quand l'outil le permet.
2. **Comparer au modèle vierge page par page** : le nombre de dessins et d'annotations. Un écart sur une page formulaire signale une signature ou un remplissage.
3. **Rendre la page en image et la REGARDER** avant toute conclusion d'absence. Un rendu à 170 dpi suffit à trancher, 300 dpi sur la zone pour une case de signature.
4. **Une pièce photographiée n'a aucune couche texte.** Un certificat de PMI, un carnet de vaccination ou une preuve de virement envoyés en photo sont illisibles pour l'extraction de texte et parfaitement lisibles à l'œil.

Exemple de lecture qui tranche : une signature manuscrite apparaît comme deux dessins de plus que le modèle sur la page du bulletin d'adhésion, et une zone « date et signatures » vide au rendu 300 dpi est la seule affirmation d'absence qui survit au contrôle visuel. Elle reste à confirmer avec la personne responsable (signature papier conservée à la crèche ?). Deux photos au nom générique peuvent être deux des pièces dites manquantes (certificat de vaccination de PMI, certificat médical d'admission signé et cacheté) : seuls les yeux les lisent.

## Vérifier une pièce photographiée

1. Rendre les pages en images (200 dpi) et réduire les photos à environ 2500 pixels de côté.
2. Lire chaque image (vision ou reconnaissance de caractères selon l'outil disponible).
3. Compléter par un rendu visuel pour les questions que la lecture ne tranche pas : signature présente, case cochée, tampon.

**Contrôler toute lecture automatique contre l'image.** Une lecture automatique peut rendre du vide ou inventer des noms et des dates plausibles. Le contrôle visuel du rendu, fait par l'assistant lui-même, prime : ne jamais écrire un nom ou une date lus par un outil sans les avoir vus sur l'image.

## PDF signés électroniquement

Un PDF signé par un service de signature en ligne (avenant, contrat) s'extrait directement : la couche texte des champs de formulaire porte les valeurs signées (dates, paraphes). Utile pour vérifier les détails d'un avenant avant de rédiger une réclamation.

## Nommage cible d'une pièce vérifiée

`TYPE - Titulaire - AAAA-MM-JJ.ext`, TYPE dans la liste fermée définie dans `references/checklist-dossier.md`. Une pièce qui garde son nom d'origine (`IMG_0001.jpeg`) n'est pas vérifiée : la distinction se lit dans le nom, sans ouvrir le fichier. C'est ce qui remplace un sous-dossier « pièces validées », qui crée deux exemplaires dont personne ne sait lequel fait foi.


---

# Référence : recrutement-workflow/references/verifier-reponses-et-suivi-rdv1.md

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
