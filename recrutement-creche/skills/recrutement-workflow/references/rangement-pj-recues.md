# Boucle « pièce jointe reçue, rangée, traces à jour »

Le tri des mails ne s'arrête pas aux brouillons : une famille qui envoie une pièce attend qu'elle soit rangée. Le dossier Drive est le **révélateur des pièces manquantes** : lister le dossier de la famille avant de conclure qu'un document est arrivé (« je les ai rangés » dans un ancien message envoyé n'est pas une preuve, c'est une intention).

## Séquence

1. **Lister le dossier de la famille** (`{{drive.dossier_familles}}`, promo en cours) et comparer avec ce que la fiche Airtable dit attendu. Un fil peut annoncer un certificat reçu qui est absent du dossier, ou une enquête annoncée comme envoyée qui n'existe pas.
2. **Télécharger la pièce jointe** depuis le message, puis la lire.
3. **Vérifier la nature du document AVANT de le nommer.** Un certificat scanné n'a pas de couche texte : le rendre en image et le regarder pour relever le titulaire, la date et la formulation (« apte à la vie en communauté »). C'est ce qui évite de ranger un document au mauvais nom (`references/verification-pieces-visuelle.md`).
4. **Déposer** dans le dossier de la famille, nom à la nomenclature du dossier : `TYPE - Titulaire - AAAA-MM-JJ.ext` (par exemple `CERTIF-MEDICAL - Léo Durand - AAAA-MM-JJ.pdf`).
5. **Relire le dossier** après dépôt : c'est la preuve du rangement.
6. **Mettre à jour le suivi de pièces** de l'enfant (statut et note avec la source : médecin et date), puis relire la plage (`references/gsheet-suivi-dossier.md`).
7. **Mettre à jour la fiche Airtable** : ajout daté dans `Prochaine action` (lire la valeur complète avant, une écriture remplace tout le champ), avec la source, le nom du fichier rangé et ce qui reste attendu.

## À ne pas oublier dans le rapport de tri

- Les tâches « famille » évidentes (brouillon de réponse) masquent les tâches « dossier » (rangement, suivi, Airtable). Les deux se livrent dans le même rapport.
- Un mail d'information avec pièce jointe (projet d'accueil individualisé d'un enfant, compte rendu d'assemblée, planning) n'appelle pas de réponse mais peut appeler une action d'agenda ou un classement : vérifier le calendrier avant de classer en « rien à faire ».
- Les relances du quotidien côté parents (sondage de permanences, assemblée générale obligatoire) se traitent en même temps : lister l'agenda de la fenêtre avant de proposer les créneaux de permanence, pour ne pas proposer un jour déjà pris.
