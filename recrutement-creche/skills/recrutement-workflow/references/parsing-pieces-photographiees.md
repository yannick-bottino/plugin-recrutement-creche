# Pièces photographiées et scannées : lire avant de conclure

Un audit de dossier fondé sur la seule couche texte déclare à tort des documents « manquants » ou « non signés » alors qu'ils sont au dossier. Cette règle s'applique avant toute conclusion d'absence.

## Pourquoi la couche texte ne suffit jamais

Un dossier famille contient trois sortes de pièces que l'extraction de texte ne voit pas :

- les **photos** de certificats, carnets de vaccination, RIB, preuves de virement (une photo n'a aucune couche texte) ;
- les **tampons image** posés sur un formulaire ;
- les **signatures manuscrites**, qui sont soit un tracé vectoriel, soit un tampon image, soit des pixels dans un scan.

Exemple type : un certificat de vaccination et un certificat médical d'admission envoyés en deux photos au nom générique (`IMG_0001.jpeg`, `IMG_0002.jpeg`) sont classés « indéterminés » par l'extraction texte, alors que ce sont deux pièces attendues. Un bulletin d'adhésion signé à la main et daté ne montre rien à la lecture texte.

## Méthode

1. **Repérer les pièces sans couche texte** : fichiers dont la première page ne rend aucun caractère, et toutes les images. Un dossier de cinq familles en compte facilement une trentaine.
2. **Préparer les pages** : rendre chaque page en image (200 dpi suffit, 300 dpi pour une zone de signature à trancher) et réduire les photos de téléphone à environ 2500 pixels de côté.
3. **Lire chaque page**, avec une seconde passe pour les pages mal orientées : plusieurs photos de carnet de vaccination sont prises à l'envers, et sans cette passe un certificat médical reste invisible. Conserver, par page, la lecture la plus riche.
4. **Garder l'origine** : chaque extrait lu est rattaché à sa page, pour que le rapport puisse citer la page exacte.
5. **Croiser** : la lecture donne le type de pièce, le titulaire, la date et les mentions attendues. Le rapport pièce par pièce se construit là-dessus, pas sur la couche texte.

## Ce qui reste à trancher à l'œil

La reconnaissance de texte ne restitue pas les champs manuscrits. Il reste à regarder :

- les **zones de signature** (une signature manuscrite est un tracé vectoriel invisible au texte et bien visible au rendu ; rendre toute la zone utile, bas de page à 300 dpi, plutôt que juger sur une vignette) ;
- les **dates manuscrites** et les **cases cochées** ;
- l'identité du titulaire quand deux parents partagent un même fichier.

## Règle d'écriture du rapport

- Une valeur non lue s'écrit `indéterminé`, **jamais** `non` ni `absent`. « Pas détecté » et « pas là » ne sont pas la même information.
- Une mention obligatoire (aptitude à la vie en collectivité, bulletin n° 3, absence d'incapacité) se cite avec l'extrait lu, ou s'écrit `indéterminé`.
- Lister à part les pages à vérifier visuellement, plutôt que de trancher en silence. Un dossier peut être complet et une signature absente : ce sont deux constats distincts.
- Ne pas recopier d'IBAN, de matricule, de numéro de casier ni d'adresse dans un livrable ou un rapport intermédiaire. Nommer la pièce, la date et le titulaire suffit.

## Poids des fichiers

Les photos et les scans sont aussi ceux qui pèsent le plus (une photo de carnet non redimensionnée peut dépasser plusieurs Mo). Redimensionner à l'archivage, pas après.
