---
name: verification-dossier
description: >-
  Analyser et vérifier l'intégralité d'un dossier d'inscription famille
  de la crèche : checklist complète, lecture des textes et des scans, rapport
  de conformité. À utiliser après l'archivage des pièces jointes d'une famille.
---

# Vérification des dossiers d'inscription

> **Paramètres.** Avant toute action, charger les paramètres de la crèche avec le skill `configuration`
> (section A). Chaque `{{clé}}` de ce fichier désigne une valeur de la table Airtable `Paramètres`. Si le
> plugin n'est pas encore configuré, proposer de lancer la configuration.

## Déclencheur

Une famille a retourné son dossier d'inscription complété par email → après archivage des PJ dans Drive, lancer une vérification complète du dossier.

## Prérequis

- Accès aux fichiers du dossier de l'enfant dans Drive (lecture du contenu, y compris des scans et images).
- Fiche Airtable de l'enfant, et le mail d'envoi de la famille pour croiser ce qu'elle annonce.
- Si l'environnement permet d'exécuter du code (Claude Code, Codex), un outil d'extraction de texte PDF et d'OCR français peut aider. Sinon, lire visuellement les pages et les images avec les capacités multimodales de l'assistant.

## Checklist des documents attendus

**Liste type, à aligner sur les modèles du dossier `{{drive.dossier_modeles_inscription}}`, qui font foi.** En cas d'écart, suivre les modèles et corriger la liste.

### A. Documents du dossier (à remplir et signer)
Ces documents sont dans le PDF scanné ou numérique du dossier d'inscription :

| Document | Vérification |
|----------|-------------|
| Convention d'entrée | Signée + date |
| Bulletin d'adhésion | Champs parents remplis + signé |
| Contrat d'accueil personnalisé | Dates d'adaptation + prénom enfant + signé |
| Fiche de renseignements médicaux | Vaccinations, allergies, médecin traitant |
| Autorisation de donner du paracétamol | Case cochée + signature |
| Intervention médicale d'urgence | Cases cochées + personnes autorisées listées |
| Administration médicaments | Signée |
| Autorisation de sortie | Case cochée + date + signature |
| Personnes autorisées | Au moins 1 personne listée |
| Droit à l'image | Cases cochées + signature |
| Déclaration remise clés | Signée |

### B. Pièces supplémentaires (hors dossier)

| Document | Vérification |
|----------|-------------|
| Vaccinations carnet de santé | Photos/PDF des pages de vaccination |
| Casier judiciaire Parent 1 | Bulletin B3 vierge, date récente |
| Casier judiciaire Parent 2 | Bulletin B3 vierge, date récente |
| Attestation honorabilité Parent 1 | Valide (pas expirée) |
| Attestation honorabilité Parent 2 | Valide (pas expirée) |
| Certificat médical enfant | Mention "apte à être gardé en collectivité", date |
| Certificat médical Parent 1 | Mention "apte à garder des enfants" |
| Certificat médical Parent 2 | Mention "apte à garder des enfants" |

### C. Pièces trésorerie

| Document | Vérification |
|----------|-------------|
| Avis d'imposition année -1 (revenus année -2) | Document officiel impots.gouv.fr |
| RIB | IBAN, titulaire du compte |
| Virement d'adhésion | Preuve de virement |
| Virement de garantie des clés | Preuve de virement |
| Données d'enquête (fichier de la CAF) | Fichier .xlsx complété |

### D. À apporter à l'adaptation (non vérifiable maintenant)

- 4 photos enfant 10×15cm portrait
- 4 photos d'identité enfant

## Procédure d'analyse

### 1. Classification des fichiers

Pour chaque fichier du dossier Drive de l'enfant :

- **PDF texte** : lire le texte directement.
- **PDF scanné** : lire chaque page comme une image, une page à la fois (OCR français si disponible, sinon lecture visuelle).
- **Images** (PNG, JPEG) : analyse visuelle (vaccinations, RIB, virements).

### 2. Documents scannés multi-pages

Traiter chaque page séparément pour éviter les dépassements de délai. Les écritures manuscrites sont mal reconnues par l'OCR : confirmer par lecture visuelle les champs remplis à la main.

### 3. Analyse par type de document

Pour chaque document texte extrait, rechercher des mots-clés :

- **Casier judiciaire** : vérifier "En l'absence de condamnation" + "BULLETIN NUMÉRO 3"
- **Attestation honorabilité** : vérifier "Ne fait l'objet d'aucune incapacité" + date validité
- **Certificat médical** : vérifier "apte à être gardé en collectivité" / "apte à garder des enfants"
- **Avis d'imposition** : vérifier "AVIS DE SITUATION DÉCLARATIVE"
- **RIB** : vérifier "IBAN" + "Relevé d'Identité Bancaire"
- **Données d'enquête** : vérifier que le fichier .xlsx est présent et complété (champs remplis, pas de cellules vides critiques)
- **Convention/Bulletin** : vérifier présence de signatures (OCR + mentions manuscrites détectables)

### 4. Rapport de conformité

Pour chaque enfant, produire un rapport structuré :

```
## ✅ Enfant PRÉNOM NOM (Promo AAAA-AAAA)

### Dossier rempli et signé
| Document | Statut | Notes |
|----------|--------|-------|

### Pièces fournies
| Document | Statut | Notes |
|----------|--------|-------|

### ❌ Problèmes identifiés
- Document X : manquant/expiré/incomplet

### ⏳ En attente (mentionné par la famille)
- Document Y : en cours selon l'email du DD/MM

### À apporter à l'adaptation
- 4 photos 10×15cm
- 4 photos d'identité
```

## Étape finale : créer le Google Sheet de suivi

Après la vérification, créer un Google Sheet récapitulatif **dans le dossier Drive de l'enfant** :

1. Titre : `Suivi Dossier - Prénom NOM`.
2. Colonnes : **Catégorie**, **Document**, **Statut**, **Notes**.
3. Données :
   - « DOCUMENTS DU DOSSIER » : les 11 documents de la section A ;
   - « PIÈCES SUPPLÉMENTAIRES » : vaccinations, casiers, attestations, certificats médicaux ;
   - « PIÈCES TRÉSORERIE » : avis d'imposition, RIB, virements, données d'enquête ;
   - « À L'ADAPTATION » : photos.
4. Mise en forme : ✅ fond vert, 🔴 fond rouge, ⏳ fond jaune ; en-têtes en gras, première ligne figée ; colonnes de largeur lisible.
5. Écrire l'URL dans le champ `Suivi GSheet` de la fiche Airtable (lire la fiche, puis remplacer la valeur du champ).

Si l'environnement ne permet pas de créer ou de mettre en forme le Sheet, fournir le tableau en texte et dire ce qui reste à faire à la main.

## Garde-fous obligatoires

Avant de livrer un rapport d'analyse :

- **PDF qui semble vierge** : l'afficher en image et le lire avant de conclure.
- **Image illisible** : tenter un autre cadrage ou un autre traitement, puis croiser avec le mail de la famille avant de conclure.
- **Croisement avec le mail** : comparer chaque document identifié à ce que la famille a annoncé avoir envoyé.

## Pièges et astuces

- **OCR imparfait** : confirmer les champs manuscrits par lecture visuelle.
- **Fichiers manquants** : certains dépôts échouent sans message. Vérifier la liste des fichiers Drive.
- **Famille avec plusieurs promos** : le dossier est dans la promo la plus récente.
- **Ne pas conclure trop vite** : si un document semble vierge ou illisible, épuiser les méthodes de lecture avant de conclure. Mieux vaut remonter un doute que livrer un faux négatif.
