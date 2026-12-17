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
