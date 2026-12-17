# Patterns d'analyse de dossier : diagnostic modèle vierge ou rempli

## Problème récurrent

Un PDF nommé « DOSSIER OK <Enfant> » peut être le modèle vierge ET contenir les données remplies en couche image (scans de formulaires manuscrits, tampons). L'extraction de texte ne voit que le texte du modèle. Ne jamais conclure avant d'avoir épuisé les trois passes.

## Diagnostic en 3 passes obligatoires

### Passe 1 : texte natif

Lire le texte de chaque page. Si le texte se limite au texte du modèle et à des champs vides (`____`), **ne pas conclure** : passer à la passe 2.

### Passe 2 : annotations de page, PAS les images

La règle « des images sur les pages formulaire = rempli » ne discrimine rien : les images d'un dossier rempli peuvent être identiques, octet pour octet, à celles du modèle vierge. Le discriminant réel est le **nombre et le type d'annotations par page** (texte saisi, tampons). Les annotations de texte libre portent la valeur saisie en clair : les lire.

### Passe 3 : rendu en haute résolution et lecture

Rendre chaque page formulaire en image (200 dpi minimum) et la lire. Si la lecture révèle des données (noms, dates, signatures), le PDF est rempli. Sans cette passe, un dossier complet peut être classé « vierge ».

## Piège symétrique

Un PDF nommé « OK » peut aussi être réellement le modèle non rempli. La procédure en 3 passes couvre les deux cas : ne jamais sauter une passe, ne jamais conclure à partir de la seule couche texte.

## Les mécanismes de remplissage et ce qu'ils imposent

| Mécanisme | Détection | Lisible ? |
|---|---|---|
| Modèle + annotations de texte libre | annotations de type texte libre | Oui, en texte |
| Modèle + tampons image | annotations de type tampon | Non, lecture de l'image requise |
| Scan raster pur | aucun texte, une image plein cadre, aucune annotation | Non, lecture de l'image requise |

Détail de la méthode et règle sur les signatures : `references/parsing-pieces-photographiees.md` et `references/verification-pieces-visuelle.md`.

## Règle dure : une absence de détection n'est pas une absence

Une pièce photographiée, un tampon ou une signature manuscrite ne laissent aucune trace dans la couche texte. Conclure « pièce manquante » ou « document non signé » sans lecture visuelle produit de faux diagnostics (vaccination et certificat médical déclarés manquants alors qu'ils étaient au dossier sous forme de deux photos). Avant d'écrire qu'une pièce manque ou qu'un document n'est pas signé : lire l'image, puis regarder le rendu.

Une case vide lue par reconnaissance de caractères vaut « indéterminé », jamais « non ».
