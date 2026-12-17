# Récap trésorerie : les familles pas encore accueillies, plus les pièces encore ouvertes

Un récap « adaptations à venir » préparé pour la vice-trésorerie (`{{emails.vice_tresorerie}}`, trésorerie `{{emails.tresorerie}}` en copie) ne doit décrire comme arrivées que des familles **pas encore accueillies**. Décrire comme arrivées des familles déjà intégrées ou en adaptation, ou de l'ancienne promo, est l'erreur à éviter.

## Cadence : mensuelle, et RAS plutôt que silence

Le point part **tous les mois**, même quand il n'y a rien : dans ce cas il dit simplement **RAS**. Un mois sans rien écrire se lit comme un oubli, pas comme une absence de sujet. Pour tout ce qui touche aux virements, mettre les deux alias dans la boucle.

## Les deux parties du récap

1. **Les arrivées** : familles **pas encore accueillies**. Filtrer sur le champ `Année cible` de la promo en cours de recrutement, pas sur la base entière. Une famille de la promo précédente ne se cite que si **son adaptation n'a pas encore eu lieu**. Une date d'adaptation qui n'est pas tenable (observation jamais réservée, silence de la famille) ne se présente pas comme une arrivée.
2. **Les pièces trésorerie encore ouvertes** sur des enfants déjà présents (avis d'imposition, RIB, adhésion, garantie des clés, questionnaire CAF).

Avant d'écrire le mail, **afficher le tableau filtré et le relire** : un enfant `Intégré` ou `En adaptation` n'a rien à faire dans la partie arrivées. Et avant d'annoncer une pièce manquante, la chercher dans les mails de la vice-trésorerie : une pièce annoncée manquante peut être reçue depuis des semaines.

## Technique Airtable

Table `Familles` (`{{airtable.table_familles}}` de la base `{{airtable.base_id}}`, et non une autre base de l'organisation).

- **`Année cible` est un `multipleSelects` : la valeur est une LISTE**, y compris pour une seule année. Pour compter ou filtrer, normaliser d'abord (joindre les valeurs en une chaîne) ; un comptage direct sur les listes échoue. Dans une formule, tester l'appartenance (`FIND('AAAA-AAAA', ARRAYJOIN({Année cible}))`).
- Une famille peut porter **deux années** (par exemple l'année précédente et l'année en cours), et certaines ont une `Année cible` vide : les compter à part, ne pas les jeter.
- Doublons fréquents laissés dans la base (même famille en `Prospect` et en `RDV 2` sous deux orthographes). Les signaler à la personne responsable, **ne pas fusionner** sans son accord.

## Ce que la vice-trésorerie attend

Par mail, dès que c'est confirmé : avis d'imposition de chaque parent, RIB, premier jour d'adaptation et tout changement de date. Détail, calendrier et règles fiscales : `references/contraintes-vice-tresorerie.md`. Un récap sans date n'a d'intérêt que s'il annonce les dossiers à ouvrir.
