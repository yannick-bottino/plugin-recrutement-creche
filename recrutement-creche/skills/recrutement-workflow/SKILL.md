---
name: recrutement-workflow
description: Gère le recrutement des familles de la crèche : traitement des mails de candidats, fiches familles dans Airtable, rendez-vous 1, 2 et 3, dossiers d'inscription, relances, désistements, effectifs et mails aux équipes internes. À utiliser dès qu'une demande parle de recrutement, de candidat, de famille, de RDV, de fiche, de dossier, de relance ou d'effectif de la crèche.
---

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
