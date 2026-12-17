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
