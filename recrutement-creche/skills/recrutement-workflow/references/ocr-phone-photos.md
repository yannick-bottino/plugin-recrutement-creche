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
