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

- **Objet vague** (« Info ») ou **vide** : répondre avec l'objet du modèle « Mail RDV 1 (premier contact) » (`{{creche.nom}} : informations et processus de recrutement`), jamais `Re: Info`. Un objet explicite aide aussi à retrouver le fil. Le fil garde son regroupement.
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
