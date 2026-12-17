# Dossiers Drive du recrutement

## Dossiers racine (dans le Drive partagé)

| Dossier | Clé | Usage |
|---------|-----|-------|
| Dossiers nouvelles familles | `{{drive.dossier_familles}}` | Dossiers individuels des familles (un sous-dossier par promo, puis un dossier par enfant) |
| Modèles du dossier d'inscription | `{{drive.dossier_modeles_inscription}}` | Modèles et documents du dossier d'inscription à envoyer aux familles |
| Versions modifiables | `{{drive.dossier_modeles_modifiables}}` | Sous-dossier des modèles éditables, sources des documents à remplir |

Autres documents de référence : dépliant de présentation (`{{drive.depliant}}`), projet pédagogique (`{{drive.projet_pedagogique}}`), questionnaire modèle (`{{drive.questionnaire_modele}}`), feuille de suivi des dossiers (`{{drive.suivi_dossiers}}`).

## Nommage et recherche

- Le dossier d'une famille est créé au nom `Prénom NOM` de l'enfant (par exemple « Léo DURAND »), pas au nom de famille seul, sous le dossier `Promo AAAA-AAAA` concerné. Les pièces rangées dedans suivent `TYPE - Titulaire - AAAA-MM-JJ.ext` (`references/verification-pieces-visuelle.md`).
- La liste des dossiers évolue à chaque famille validée : **toujours lister le contenu réel du dossier parent** avant de chercher un dossier de famille, et recouper avec le champ `Dossier Drive` de la fiche Airtable. Ne jamais se fier à une liste mémorisée.

## Document vierge reçu d'un tiers

Quand un professionnel ou le secrétariat envoie un formulaire vierge à jour (remplaçant des documents plus anciens), il se range dans le dossier des modèles du dossier d'inscription (`{{drive.dossier_modeles_inscription}}`), et non dans les versions modifiables (ce sont les sources éditables).

- Nommer le fichier `TYPE - formulaire vierge - AAAA-MM-JJ.pdf` (date du jour de réception), pas le nom brut de la pièce jointe.
- Après le dépôt, **relister le dossier** pour confirmer le rangement avant de l'annoncer : la réponse d'une création de fichier ne montre pas toujours le dossier parent.

## Partage des documents envoyés aux familles

Tout fichier envoyé à une famille par lien Drive doit être partagé en **« Toute personne disposant du lien », lecteur**. Sans ce partage, la famille tombe sur l'écran « Un accès vous a été demandé » et écrit pour demander pourquoi.

- Fichiers concernés : le dépliant (`{{drive.depliant}}`) et le projet pédagogique (`{{drive.projet_pedagogique}}`), qui n'ont souvent que des permissions nominatives.
- Avant d'envoyer le lien, vérifier les permissions du fichier : s'il n'y a pas d'accès « toute personne disposant du lien », l'ajouter (lecteur).
- Quand une famille signale un accès refusé sur un document de recrutement, c'est ce réglage (pas un souci de droit de la famille) : corriger le partage, répondre « réglage du fichier corrigé, réessayez le même lien ».
