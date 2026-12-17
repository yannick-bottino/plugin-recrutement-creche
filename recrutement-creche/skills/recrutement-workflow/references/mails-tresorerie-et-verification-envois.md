# Mails trésorerie en Cc et vérification des envois

## Mails de la trésorerie en Cc du recrutement (RIB, avis d'imposition, justificatifs)

Quand la trésorerie (`{{emails.tresorerie}}`) ou la vice-trésorerie (`{{emails.vice_tresorerie}}`) écrit à une famille avec `{{emails.recrutement}}` en Cc (objets type « RIB », « Avis d'imposition », « justificatifs »), il s'agit presque toujours d'une famille **active** de la base (validée ou en adaptation), pas d'un dossier inconnu.

- L'objet peut reprendre un nom de fichier (par exemple « RIB - Avis d'imposition Durand ») qui ne contient ni le prénom de l'enfant ni les deux noms de parents. **Chercher la fiche par le prénom de l'enfant ET par les noms des parents** avant de conclure « famille absente d'Airtable ». La recherche d'Airtable est floue : une recherche sur un prénom peut remonter une autre famille, donc croiser plusieurs requêtes (nom complet, prénom de l'enfant, adresse du parent) avant de créer une fiche ou de déclarer une absence.
- La demande de la trésorerie fait foi pour la pièce attendue. Tracer la demande et la relance dans la fiche (`Prochaine action` datée) même si l'action est portée par la trésorerie : un échange de la vice-trésorerie avec une famille, passé en Cc du recrutement, se trace dans `Notes famille` ou `Prochaine action` (entrée `[JJ/MM]`) même sans action du recrutement.
- Une pièce envoyée directement à la vice-trésorerie **n'arrive pas dans le Drive** : lui demander de la transmettre à `{{emails.recrutement}}` pour qu'elle rejoigne le dossier de l'enfant.

## Champs journaux dans Airtable

`Prochaine action` et `Notes famille` sont des **journaux datés** : l'historique complet reste dans le champ, chaque entrée préfixée `[JJ/MM]`. Toujours lire la valeur actuelle puis concaténer. Une écriture remplace tout le champ : ne jamais écraser.

## Vérifications après envoi

- **Relire le message envoyé après chaque envoi** : destinataire (To et Cc), expéditeur réel, objet, pièces jointes. Une réponse construite sur un fil dont le dernier message est parti d'une autre adresse (par exemple l'adresse personnelle et non l'alias) peut partir vers la mauvaise adresse. Si le destinataire est faux, le signaler à la personne responsable, qui décide de la suite.
- **L'expéditeur est l'alias `{{emails.recrutement}}`**. Un nom d'affichage accentué peut faire réécrire silencieusement l'expéditeur vers le compte principal : vérifier l'expéditeur réel après envoi, et préférer un nom d'affichage sans accent (« L'equipe Recrutement {{creche.nom_court}} ») quand le connecteur ne garantit pas l'alias.
- **Mails transactionnels** (facture ou notification d'un service en ligne) : l'adresse de l'expéditeur n'est pas une boîte lue, mais l'en-tête de réponse (Reply-To) porte l'adresse humaine. Vérifier le destinataire après envoi.

## Réponse à une préinscription

Pour une famille qui écrit en préinscription (futur parent, entrée à plus de 12 mois), la réponse s'appuie sur le modèle « Mail RDV 1 (premier contact) » de la table `Templates Mails`, pas sur une version courte : structure complète (présentation, âge minimum et méthode pédagogique, 3 étapes détaillées avec durées et présence des deux parents, lien du dépliant, demande des informations d'inscription), adaptée à la promo visée, sans inventer de date de RDV 1. Règle complète : `references/mails-diffusion-familles.md`.

## Mettre à jour le suivi des pièces

Les statuts du Google Sheet de suivi se mettent à jour selon `references/gsheet-suivi-dossier.md`.

Les statuts du suivi **ne prouvent rien** : une pièce reçue peut n'avoir jamais été cochée. Avant d'annoncer une relance sur une pièce manquante, **ouvrir le Drive et lire le document**, puis comparer à la ligne du suivi. Une pièce annoncée manquante à tort coûte une relance inutile et décrédibilise le suivi. Attention aussi au **nom de fichier trompeur** : un fichier nommé « vaccins » peut être un certificat de vaccination de PMI et non un carnet, ou porter une date qui n'est pas celle du document. Lire la pièce, pas son nom.

## Calendrier de la vice-trésorerie

Le calcul du taux horaire et le prélèvement sont côté trésorerie, mais ils dépendent d'une échéance que le recrutement doit alimenter :

- la date d'adaptation doit être connue de la vice-trésorerie **avant le jour limite du mois précédent** fixé par elle (le mandat de prélèvement est lancé le {{tresorerie.jour_mandat}} du mois) ;
- le point de départ de la facturation est `{{tresorerie.debut_facturation}}` et le prélèvement tombe en début de mois suivant.

Une date transmise après la limite décale le prélèvement d'un mois. Règle qui reste vraie : **tenir la date d'adaptation à jour dans la fiche (`Adaptation souhaitée`) dès qu'elle est posée**, et la communiquer à la vice-trésorerie sans attendre. La date d'adaptation vit dans Airtable, pas dans le Drive ni dans le suivi des pièces. L'existence d'une date dans Airtable ne prouve pas qu'elle a été transmise : vérifier l'envoi. Échéances, fermeture annuelle et état des échanges : `references/contraintes-vice-tresorerie.md`.

L'échéance se heurte au calendrier réel : le jour limite peut tomber un week-end ou pendant une fermeture de la crèche. La date limite réelle est alors le dernier jour ouvré avant, et une entrée juste après une fermeture se tranche plusieurs semaines à l'avance. **Une fiche `Validé` avec une date d'adaptation proche et sans dossier constitué est un signal d'alerte.**

## Avis d'imposition : l'année et le nombre comptent

- La trésorerie calcule le taux horaire sur l'avis d'imposition de l'**année N-2** (avis établi en N-1, sur les revenus de N-2, N étant l'année du taux). Un avis plus récent est refusé pour le taux de l'année en cours. À chaque changement d'année civile, la pièce attendue passe à l'avis établi l'année précédente : pour une entrée en début d'année, demander le bon millésime.
- **Un avis par parent** ayant la charge de l'enfant. Les revenus du second parent comptent tant que le couple n'est pas séparé, même s'il vit à l'étranger.
- **Vérifier l'année AVANT de cocher la ligne.** Un fichier dont le nom indique la bonne année peut contenir un autre millésime. Lire l'en-tête du document (« avis établi en … », « impôt sur le revenu … ») ; ne pas se fier au nom du fichier, qu'un renommage a pu rendre générique. Si la première page n'a pas de texte exploitable, lire l'en-tête de la page suivante ou regarder le rendu image (`references/verification-pieces-visuelle.md`). Les montants peuvent sortir dans le désordre : apparier libellé et montant par position avant de citer un chiffre.
- **Deux millésimes, deux noms.** Quand le dossier contient deux avis, mettre l'année dans le nom (`IMPOTS - Famille Durand - AAAA (revenus AAAA).pdf`). Un nom générique masque le mauvais millésime. Renommer l'ancien, ne jamais jeter de pièce.
- **Base de calcul : celle fixée par le règlement intérieur de la crèche.** Ne jamais transmettre un autre montant de l'avis à la place.
- **Changement de situation financière ou familiale** (chômage, naissance, divorce) : le règlement prévoit une révision sur justificatifs. C'est la seule réponse factuelle à une famille qui demande un aménagement du taux : citer la clause, ne pas l'apprécier soi-même, router vers la vice-trésorerie.
- Le libellé de la ligne dans le suivi doit dire qu'il faut **un avis par parent**, sinon la pièce manquante ne se voit dans aucun outil.

## Le règlement intérieur, source de droit

Une famille qui conteste un montant, demande un aménagement ou interroge les permanences se répond avec le règlement intérieur, **citation à l'appui, jamais de mémoire**. Il est versionné : utiliser la version en vigueur (la copie locale peut être périmée). Ce qui relève du recrutement : **citer la clause et router l'appréciation vers la trésorerie**. Ne jamais trancher soi-même un montant, un aménagement ou une exception.

## Répondre à un mail de reproche sur le process

Déclencheur : la vice-trésorerie écrit que le process ne suit pas ou qu'elle n'a pas eu les informations à temps.

Méthode, dans cet ordre :

1. **Reconstruire la chronologie avant d'écrire**, depuis les sources et non de mémoire : fil Gmail complet (y compris les échanges des mois précédents), `Prochaine action` de la fiche, suivi des pièces, contenu du dossier Drive, document de passation.
2. **Trancher qui avait quoi, et quand** : date d'adaptation fixée et transmise ou non, pièces reçues par la trésorerie à quelle date, fenêtre d'échéance ouverte ou non.
3. **Tenir trois blocs** : (a) la contrainte que le recrutement ne connaissait pas, dite factuellement et sans reproche ; (b) ce qui est de son côté, avoué nommément ; (c) ce qui ne l'est pas, adossé à des dates. Phrase qui fait le travail : « sans qu'on me l'écrive, je ne peux pas deviner qu'une date est critique pour vos traitements ».
4. **Répondre par un dispositif, pas par un argument de ton** : accès à Airtable, tenue de la date d'adaptation dans la fiche, correction de la checklist, échéance inscrite dans la passation.
5. **Clore par « Prochaines actions »** : deux listes courtes (« De ton côté » / « De mon côté »), chaque ligne actionnable et nommée, plus ce qui relève de la famille. Terminer par « Ok pour toi ? » avant la signature.
6. **Ne rien envoyer sans accord.** Présenter le brouillon entier (To, Cc, objet, corps) en clair et le créer dans le fil, avec tous les participants du fil en copie ; envoi seulement après « envoie ». Elle ajuste les destinataires dans Gmail si besoin.

Écarter en une ligne les propositions qui exposent des données nominatives (par exemple annoncer des dates d'adaptation dans un groupe de parents), avec l'alternative retenue (mail direct).

## Où vivent les pièces

- **Airtable** : table `Familles` (`{{airtable.table_familles}}`), une fiche par enfant. Champs de pilotage : `Etat`, `Adaptation souhaitée`, `Dossier Drive`, `Suivi GSheet`, `Prochaine action` (journal daté).
- **Suivi des pièces** : un Google Sheet par enfant, checklist pièce par pièce, avec les sections trésorerie. La date d'adaptation n'y figure pas.
- **Drive** : `{{drive.dossier_familles}}`, un dossier par enfant, pièces nommées `TYPE - Titulaire - AAAA-MM-JJ.ext`.
- **Document de passation** : « qui fait quoi », règles de validité des pièces, index du Drive. On le met à jour quand une échéance nouvelle apparaît.

## Contrôles à chaque revue de pipeline

1. **Fiche active sans dossier** : état `Validé` ou `En adaptation` avec `Dossier Drive` ou `Suivi GSheet` vide.
2. **Millésime de l'avis d'imposition** : une pièce marquée reçue ne dit pas le bon millésime. Vérifier le libellé ET la pièce.
3. **Suivi décalé** : certaines lignes perdent leur libellé de document et portent la note dans une autre colonne. Une ligne au libellé vide n'est pas une pièce manquante : le dire, ne pas la compter comme absente.

**La checklist des pièces vit à trois endroits, corriger les trois** : le PDF du dossier d'inscription envoyé aux familles (dossier `{{drive.dossier_modeles_inscription}}`), qui détermine ce que les familles envoient ; la référence `references/checklist-dossier.md` ; et les suivis de pièces. Une correction faite dans un seul endroit laisse la famille n'envoyer qu'une pièce.

## Deux réflexes de fin de session

- Quand la personne dit « j'ai ajusté et envoyé », relire le dernier message du fil (libellé envoyé, To, Cc, corps) : ses ajustements changent la copie et parfois le corps, le brouillon déposé n'est pas ce qui est parti.
- Quand elle demande de « relire ma réponse et sortir les prochaines étapes », le livrable est un **inventaire par catégorie** (documents à mettre à jour, droits à ouvrir, données à corriger, relances familles, relances côté partenaire, échéances, décisions à prendre) avec ce qui bloque quoi et ce qui est exécutable tout de suite. Pas un récit.
