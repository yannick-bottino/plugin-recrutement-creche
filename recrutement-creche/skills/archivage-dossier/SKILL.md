---
name: archivage-dossier
description: >-
  Archiver les pièces jointes d'un dossier d'inscription famille dans le Drive
  de la crèche, dans le dossier de la promo concernée, puis stocker le lien
  dans la fiche Airtable. À utiliser quand une famille retourne son dossier
  complété par mail avec des pièces jointes.
---

# Archivage des dossiers familles (pièces jointes Gmail vers Drive)

> **Paramètres.** Avant toute action, charger les paramètres de la crèche avec le skill `configuration`
> (section A). Chaque `{{clé}}` de ce fichier désigne une valeur de la table Airtable `Paramètres`. Si le
> plugin n'est pas encore configuré, proposer de lancer la configuration.

## Flux

Mail famille avec pièces jointes → identifier l'enfant dans Airtable → créer le dossier de promo si besoin → créer le dossier de l'enfant → récupérer les pièces jointes dans Gmail → les déposer dans Drive → stocker l'URL dans Airtable → créer le Google Sheet de suivi.

## Ressources utilisées

| Ressource | Source |
|-----------|--------|
| Base Airtable du recrutement, table des familles | `{{airtable.base_id}}`, `{{airtable.table_familles}}` |
| Champs de la fiche | `Dossier Drive` (URL), `Suivi GSheet` (URL), `Année cible` (liste) |
| Dossier Drive parent des dossiers familles | `{{drive.dossier_familles}}` |

## Arborescence cible

```
Dossiers familles
├── Promo AAAA-AAAA
│   ├── Prénom NOM
│   │   ├── dossier_inscription.pdf
│   │   └── justificatif_domicile.jpg
│   └── Prénom NOM (autre enfant)
└── Promo AAAA-AAAA suivante (créée si besoin)
```

## Étapes

### 1. Identifier la fiche Airtable

Depuis le mail entrant, retrouver l'enfant dans la table des familles :

- par prénom de l'enfant et noms des parents, ou par adresse mail des parents (`Email Parent 1`, `Email Parent 2`) ;
- relever `Année cible` (liste, ex. `["AAAA-AAAA"]`) et le prénom exact de l'enfant.

### 2. Créer le dossier de promo

Dans le dossier parent des dossiers familles, chercher un dossier `Promo AAAA-AAAA`. S'il n'existe pas, le créer.

### 3. Créer le dossier de l'enfant

Dans le dossier de promo, créer un dossier nommé `Prénom NOM` : le **prénom exact de l'enfant** (champ `Enfant`) suivi du nom de famille en majuscules (champ `Nom de famille`), comme dans `references/drive-folders.md`. S'il existe déjà, le réutiliser.

### 4. Récupérer et déposer les pièces jointes

Pour chaque pièce jointe du mail : la télécharger depuis Gmail, puis la déposer dans le dossier Drive de l'enfant en gardant d'abord le nom d'origine. Une fois la pièce vérifiée (skill `verification-dossier`), elle est renommée `TYPE - Titulaire - AAAA-MM-JJ.ext` : un nom d'origine (`IMG_0001.jpeg`) signale une pièce pas encore vérifiée (`references/verification-pieces-visuelle.md`). Formats attendus : PDF (dossier d'inscription), JPG ou PNG (justificatifs), DOCX.

Si la plateforme ne permet pas de transférer un fichier de Gmail vers Drive, le dire à la personne responsable et lui indiquer les fichiers à déposer à la main. Ne pas prétendre que l'archivage est fait. Relister le dossier après dépôt pour le vérifier.

### 5. Stocker l'URL du dossier dans Airtable

Récupérer le lien du dossier de l'enfant et l'écrire dans le champ `Dossier Drive` de la fiche. Un lien Drive envoyé ensuite à une famille doit être partagé « toute personne disposant du lien ».

### 6. Créer le Google Sheet de suivi (optionnel)

Après archivage et vérification, créer dans le dossier de l'enfant un Google Sheet :

- titre : `Suivi Dossier - Prénom NOM` ;
- colonnes : **Catégorie**, **Document**, **Statut**, **Notes** ;
- quatre sections : documents du dossier, pièces supplémentaires, pièces trésorerie, à l'adaptation ;
- statuts avec mise en couleur : vert (conforme), rouge (problème), jaune (en attente) ;
- écrire l'URL dans le champ `Suivi GSheet` de la fiche (lire la fiche, puis remplacer la valeur du champ).

La procédure détaillée est dans le skill verification-dossier.

## Cas particuliers

- Plusieurs enfants d'une même famille : une fiche et un dossier Drive par enfant.
- Promo inexistante : créer le dossier de promo.
- Dossier enfant existant : le réutiliser et ajouter les nouveaux fichiers.
- Mail sans pièce jointe : ne rien créer, le signaler.
- Dossier reçu en plusieurs mails : tout archiver dans le même dossier enfant.
