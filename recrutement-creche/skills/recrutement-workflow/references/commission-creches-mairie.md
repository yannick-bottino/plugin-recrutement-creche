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
