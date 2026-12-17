# Tableau des effectifs et fiche contacts (Google Sheets partagé avec les familles)

Opération annuelle (rentrée) : un parent prépare le tableau « Fiche Contacts » de l'année, et la personne responsable du recrutement le complète avec les contacts des nouvelles familles dont l'entrée est confirmée. Capacité de la crèche : `{{creche.capacite}}` places. Un seul et même document : la fiche contacts de l'année est le tableau des effectifs.

## Le fichier

- **Google Sheets** « Fiche Contacts » de la promo en cours (`{{drive.fiche_contacts}}`), feuille unique.
- **7 colonnes** : A Enfant (prénom en MAJUSCULES, saut de ligne, date de naissance `JJ/MM/AAAA`, dans la même cellule), B Fonction, C Contact fonction, D Parents (un par ligne), E Téléphones (un par ligne), F Adresses mail (une par ligne), G PETIT/GRAND.
- Le tableau contient les enfants déjà à la crèche avec leurs rôles associatifs (vice-trésorerie, secrétariat, RH, recrutement, etc.). Les nouvelles familles n'ont pas encore de fonction : laisser B et C **vides** (rôles attribués en assemblée générale).

## Source de vérité : Airtable

- Table `Familles` (`{{airtable.table_familles}}`). **`Etat` = `Validé`** = entrée confirmée pour l'année cible. Les familles `Validé` dont `Année cible` contient la promo en cours sont celles à ajouter.
- Ne PAS ajouter : les familles `En adaptation` ou `Intégré` déjà présentes dans le tableau, ni les enfants `Intégré` dont l'année cible ne couvre pas la promo en cours (sortis). Vérifier l'`Année cible` avant d'ajouter.
- Le dossier de chaque famille `Validé` est dans le champ `Dossier Drive` de la fiche : lister son contenu pour chercher les informations manquantes.

## Méthode

1. **Lire la feuille** (valeurs affichées) et repérer la dernière ligne non vide : on écrit à la suite, sans écraser les lignes existantes.
2. **Lister les familles à ajouter** dans Airtable selon les critères ci-dessus.
3. **Écrire les nouvelles lignes** en **mode texte brut** (jamais d'interprétation automatique : une date `JJ/MM/AAAA` serait transformée en date et casserait le format texte multiligne). Un saut de ligne dans la valeur est un vrai saut de ligne dans la cellule. Les dates de naissance, au format ISO dans Airtable, s'écrivent `JJ/MM/AAAA` dans le tableau.
4. **Relire la plage écrite** pour vérifier.

## Colonne PETIT/GRAND : se calcule sur la date de naissance

Airtable a trois choix de `Catégorie` (Grand, Petit, Tout-petit) ; le tableau n'a que PETIT et GRAND (Grand devient GRAND ; Petit et Tout-petit deviennent PETIT). **Mais la colonne ne se recopie pas du champ `Catégorie`** : ce champ n'est pas recalé au changement d'année scolaire, donc recopié il donne un PETIT/GRAND faux pour toute la promo en cours.

Règle qui tient : PETIT/GRAND se calcule sur `Date de naissance`. **Grand = né en (année de début de l'année scolaire moins 2)**. Méthode complète, filtres de comptage et pièges (doublon d'une même famille, `Suspendu`, `Validé` non entré, année cible incomplète) : `references/effectif-petits-grands.md`.

## Pièges

- **Téléphones compacts dans Airtable** (`0600000000`) : les formater `06 00 00 00 00`, comme les lignes existantes.
- **Trous dans Airtable** (téléphone ou mail d'un parent manquant, parent 2 jamais renseigné quand le bulletin est rempli par un seul parent) : vérifier chaque famille `Validé` champ par champ (2 parents, 2 téléphones, 2 mails, naissance), laisser la cellule partiellement vide (le téléphone seul sur la première ligne), signaler les trous à la personne responsable. Ne pas bloquer le remplissage sur les trous.
- **Téléphone introuvable** : épuiser les sources dans l'ordre : Airtable, puis le bulletin d'adhésion (dossier Drive de la famille ; les scans manuscrits sont souvent illisibles en reconnaissance de texte, les lire en image), puis Gmail (signatures des échanges).
- **Informations manquantes** : les demander dans le mail en cours à la famille, jamais dans un mail séparé. Chercher d'abord dans Gmail (signatures des échanges de recrutement).
- **Bulletin d'adhésion scanné illisible** : ne pas insister, noter le trou et demander.
- Ne pas recopier de données de contact dans un rapport au-delà de ce que le tableau exige.
