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
