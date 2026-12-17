# Diffuser un document à plusieurs familles (mails administratifs ponctuels)

Cas type : envoyer une nouvelle version d'un document (fiche d'autorisation, règlement, formulaire) fourni par `{{direction.prenom}}` (`{{direction.fonction}}`) à toutes les familles arrivées depuis une date donnée, plus une réponse à `{{direction.prenom}}` et, au besoin, un mail dédié à une famille qui avait demandé le document. Tous les mails partent depuis l'alias `{{emails.recrutement}}`. Le plugin crée les brouillons, les présente, et n'envoie qu'après « envoie » ; chaque mail est relu après envoi.

## Réponse de premier contact (RDV 1) : reprendre le modèle, jamais le paraphraser

- Le mail de premier contact reprend le **texte intégral** du modèle « Mail RDV 1 (premier contact) » de la table `Templates Mails` (`{{airtable.table_templates}}`) : la présentation, l'âge minimum et la méthode pédagogique, les **3 étapes en puces**, le lien du dépliant, le bloc « informations à (re)préciser ».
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
