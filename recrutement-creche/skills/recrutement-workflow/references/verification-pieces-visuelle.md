# Vérifier une pièce de dossier : ce que l'extraction texte ne voit pas

À appliquer avant toute phrase du type « il manque X » ou « ce document n'est pas signé ». Un audit mené en requêtes textuelles seules a déjà déclaré manquantes des pièces présentes et non signée une pièce signée.

## Les mécanismes de remplissage d'un dossier d'inscription

Un même dossier peut être rempli de plusieurs façons, et chacune demande un test différent.

| Mécanisme | Détection | Contenu lisible ? |
|---|---|---|
| Texte saisi au clavier (annotations de formulaire) | Les annotations de page de type texte libre | Oui, la valeur saisie est lisible |
| Tampons image | Les annotations de page de type tampon | Non, lecture de l'image requise |
| Scan raster pur | Aucun texte, une image plein cadre, aucune annotation | Non, lecture de l'image requise |
| Signature manuscrite | **Dessin vectoriel** (pas une annotation) | Non par extraction texte, visible au rendu |

**Piège : la présence d'images sur une page ne prouve rien.** Les pages du modèle vierge peuvent déjà contenir des images (résidus d'un logiciel de bureautique), donc « il y a des images sur les pages formulaire » ne prouve pas qu'un dossier est rempli. Le bon discriminant pour une saisie est le nombre d'annotations de la page, et pour une signature le nombre de dessins comparé au modèle vierge.

## Règle dure

Avant d'écrire « manquant » ou « non signé » :

1. **Compter les annotations par page**, avec leur type et leur position, quand l'outil le permet.
2. **Comparer au modèle vierge page par page** : le nombre de dessins et d'annotations. Un écart sur une page formulaire signale une signature ou un remplissage.
3. **Rendre la page en image et la REGARDER** avant toute conclusion d'absence. Un rendu à 170 dpi suffit à trancher, 300 dpi sur la zone pour une case de signature.
4. **Une pièce photographiée n'a aucune couche texte.** Un certificat de PMI, un carnet de vaccination ou une preuve de virement envoyés en photo sont illisibles pour l'extraction de texte et parfaitement lisibles à l'œil.

Exemple de lecture qui tranche : une signature manuscrite apparaît comme deux dessins de plus que le modèle sur la page du bulletin d'adhésion, et une zone « date et signatures » vide au rendu 300 dpi est la seule affirmation d'absence qui survit au contrôle visuel. Elle reste à confirmer avec la personne responsable (signature papier conservée à la crèche ?). Deux photos au nom générique peuvent être deux des pièces dites manquantes (certificat de vaccination de PMI, certificat médical d'admission signé et cacheté) : seuls les yeux les lisent.

## Vérifier une pièce photographiée

1. Rendre les pages en images (200 dpi) et réduire les photos à environ 2500 pixels de côté.
2. Lire chaque image (vision ou reconnaissance de caractères selon l'outil disponible).
3. Compléter par un rendu visuel pour les questions que la lecture ne tranche pas : signature présente, case cochée, tampon.

**Contrôler toute lecture automatique contre l'image.** Une lecture automatique peut rendre du vide ou inventer des noms et des dates plausibles. Le contrôle visuel du rendu, fait par l'assistant lui-même, prime : ne jamais écrire un nom ou une date lus par un outil sans les avoir vus sur l'image.

## PDF signés électroniquement

Un PDF signé par un service de signature en ligne (avenant, contrat) s'extrait directement : la couche texte des champs de formulaire porte les valeurs signées (dates, paraphes). Utile pour vérifier les détails d'un avenant avant de rédiger une réclamation.

## Nommage cible d'une pièce vérifiée

`TYPE - Titulaire - AAAA-MM-JJ.ext`, TYPE dans la liste fermée définie dans `references/checklist-dossier.md`. Une pièce qui garde son nom d'origine (`IMG_0001.jpeg`) n'est pas vérifiée : la distinction se lit dans le nom, sans ouvrir le fichier. C'est ce qui remplace un sous-dossier « pièces validées », qui crée deux exemplaires dont personne ne sait lequel fait foi.
