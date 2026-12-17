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
