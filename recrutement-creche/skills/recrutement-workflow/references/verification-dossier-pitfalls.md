# Pièges de la vérification d'un dossier

## Charger la procédure avant toute analyse

Avant tout OCR ou analyse d'un dossier d'inscription, appliquer la procédure complète de vérification (skill `verification-dossier` : checklist, lecture des pièces, rapport de conformité, mise à jour du suivi). Un champ Airtable manquant se demande **dans le mail en cours**, jamais dans un mail séparé.

## Questionnaire CAF : fichier Excel dans le Drive, pas un tableur Google natif

Les familles remplissent le questionnaire de l'enquête CAF (`{{drive.questionnaire_modele}}` est le modèle) dans un fichier Excel déposé dans leur dossier Drive, souvent ouvert en ligne. L'interface de tableur Google refuse de lire certains fichiers Excel non convertis (erreur « le document ne doit pas être un fichier Office »).

- Vérification : télécharger le fichier depuis le Drive et le lire comme un fichier Excel, ou le convertir en tableur Google avant lecture.
- Contrôler les cellules attendues : allocation CAF (oui ou non), matricule allocataire, régime, date de naissance de l'enfant, code postal. Ne pas recopier le matricule dans un rapport ou une note.

## Lecture de texte sur capture d'écran

Quand une pièce ou une capture n'est lisible que par reconnaissance de caractères, appliquer `references/ocr-phone-photos.md`. Lire l'image elle-même reste le contrôle de référence.

## Dépôt dans le Drive : vérifier le résultat

Un dépôt de fichier dans le Drive peut échouer sans erreur visible (aucun identifiant de fichier renvoyé). Après tout dépôt, **relister le dossier** et vérifier que le fichier y est, au bon nom, dans le bon dossier (`TYPE - Titulaire - AAAA-MM-JJ.ext`).
