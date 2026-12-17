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
