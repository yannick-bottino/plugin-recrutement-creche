# Modèles de mails à créer pendant la configuration

Ces six modèles sont ajoutés dans la table `{{airtable.table_templates}}` (Templates Mails) de la nouvelle
crèche : un enregistrement par modèle, avec les champs `Nom du template`, `Étape liée`, `Objet` et `Corps`.
Copier le texte du bloc `text` tel quel dans `Corps`. Les noms ci-dessous sont les noms standard utilisés à la création : le plugin retrouve chaque modèle par la clé `modeles.*` des paramètres, qui peut porter un autre nom si la crèche avait déjà ses modèles.

Notes pour l'assistant :

- Les corps sont écrits au **vouvoiement**. Si `{{style.adresse_familles}}` vaut `tutoiement`, transposer au
  tutoiement en créant les modèles (vous, votre, vos deviennent tu, ton, tes), sans changer la structure.
- Les `{{clé}}` sont des paramètres de la crèche : les laisser tels quels dans les modèles. Le plugin les
  remplace par la valeur de la table Paramètres au moment de préparer chaque brouillon, ce qui garde les
  modèles à jour quand un paramètre change. Les `{Parent 1}`, `{Enfant}` et autres accolades simples sont des
  données de la fiche famille : ne jamais les remplacer dans le modèle.
- Le premier contact part avec deux pièces jointes : le dépliant (`{{drive.depliant}}`) et le projet
  pédagogique (`{{drive.projet_pedagogique}}`), téléchargés depuis Drive.
- Aucun modèle ne contient de date ni de créneau inventé. Une date inconnue reste une variable.

---

## Mail RDV 1 (premier contact)

Étape liée : Prospect

Objet : {{creche.nom}} : informations et processus de recrutement

```text
Bonjour {Parent 1}, bonjour {Parent 2},

Merci pour votre message. Je m'appelle {{responsable.prenom}} et je suis {{responsable.fonction}} à
{{creche.nom}} ({{creche.type}}, {{creche.ville}}). Nous accueillons les enfants à partir de
{{creche.age_minimum}}. Vous trouverez en pièce jointe notre dépliant de présentation et notre projet
pédagogique, qui vous donnent un premier aperçu de la crèche.

Le recrutement se déroule en trois étapes :
- Étape 1 : une visio d'information d'environ 1h30, souvent avec d'autres familles, à {{rdv.horaire_visio}}.
  La présence des deux parents est nécessaire.
- Étape 2 : une observation à la crèche avec {Enfant}, de {{rdv.horaire_observation}}, à l'adresse suivante :
  {{creche.adresse}}.
- Étape 3 : une visio d'environ 1h30, à {{rdv.horaire_visio}}, avec les deux parents et un professionnel de
  la crèche. C'est à ce moment que nous décidons ensemble de la suite.

Je n'ai pas encore de date de visio à vous proposer. Je vous préviens dès qu'une session est fixée.

Pour compléter votre fiche, pourriez-vous me préciser par retour de mail : la date de naissance (ou la date
prévue) et le prénom de votre enfant, vos professions respectives, votre adresse postale et votre mode de
garde actuel ?

Bien à vous,

{{responsable.signature}}
```

---

## Confirmation RDV 1

Étape liée : RDV 1

Objet : RDV 1 : visio d'information le {Date RDV}

```text
Bonjour {Parent 1}, bonjour {Parent 2},

C'est noté : on se retrouve le {Date RDV}, à {Heure RDV}, pour une visio d'information d'environ 1h30 avec
d'autres familles, sur ce lien :
{{rdv.lien_visio}}

Merci d'être là tous les deux. Je vous joins le projet pédagogique de la crèche et le menu de la semaine, pour
la curiosité.

À très vite,

{{responsable.signature}}
```

Note pour l'assistant : quand une famille confirme le RDV 1 sans avoir reçu de premier contact, le plugin
réunit ce mail et le modèle « Mail RDV 1 (premier contact) » en un seul envoi (règle du skill
`recrutement-workflow`). Ne pas créer un modèle supplémentaire pour ce cas.

---

## Mail réservation RDV 2

Étape liée : RDV 2

Objet : RDV 2 - Créneau d'observation à la crèche

```text
Bonjour {Parent 1},

Comme promis, voici le lien pour choisir votre créneau pour l'heure d'observation à la crèche (RDV 2) :

{{rdv.lien_reservation_rdv2}}

C'est de {{rdv.horaire_observation}} à l'adresse suivante : {{creche.adresse}}.
Venez tous les trois avec {Enfant} !

Une fois votre créneau choisi, je valide avec les professionnels de la crèche et je vous confirme la date
définitive et les modalités. Ils seront prévenus de votre venue et vous accueilleront sur place.

À très vite,

{{responsable.signature}}
```

---

## Confirmation RDV 2

Étape liée : RDV 2

Objet : RDV 2 : observation à la crèche le {Date RDV}

```text
Bonjour {Parent 1}, bonjour {Parent 2},

C'est confirmé : on vous attend le {Date RDV}, de {{rdv.horaire_observation}}, à la crèche :
{{creche.adresse}}.

Les professionnels sont prévenus de votre venue. Venez avec {Enfant}, vous pourrez observer la vie de la
crèche et poser toutes vos questions.

Quelques consignes pratiques :
- [Consignes pratiques de la crèche : à compléter]

À très vite,

{{responsable.signature}}
```

Note pour l'assistant : ne jamais inventer les consignes pratiques (code d'entrée, chaussures, poussettes,
accès). Pendant la configuration, demander à la personne les consignes propres aux locaux, puis remplacer la
ligne entre crochets par une puce par consigne. Si elle n'en a pas, supprimer le bloc « Quelques consignes
pratiques » et sa ligne. C'est le seul mail où le skill autorise une liste à puces dans le corps, avec
celui du premier contact (étapes du process).

---

## Confirmation RDV 3

Étape liée : RDV 3

Objet : RDV 3 : visio de validation le {Date RDV}

```text
Bonjour {Parent 1}, bonjour {Parent 2},

Merci pour votre venue, le retour de l'équipe est positif et {Enfant} a l'air de s'être senti à l'aise. Si
c'est toujours bon pour vous, la dernière étape est une visio de validation.

On se retrouve le {Date RDV}, à {Heure RDV}, pour environ 1h30, sur ce lien :
{{rdv.lien_visio}}

La présence des deux parents est nécessaire. Un membre de l'équipe de la crèche sera là également. Je vous
joins le projet pédagogique pour le relire si vous le souhaitez.

À très vite,

{{responsable.signature}}
```

Note pour l'assistant : ce modèle est le cas standard (RDV 3 le lendemain ou plus tard). Pour un RDV 3 le
même jour que le RDV 2, le skill demande de ne pas l'utiliser tel quel : rédiger un brouillon libre.

---

## Mail confirmation inscription

Étape liée : Inscription

Objet : Votre inscription à {{creche.nom}}

```text
Bonjour {Parent 1}, bonjour {Parent 2},

Bonne nouvelle : la décision est collective et {Enfant} est accepté à {{creche.nom}}. Bienvenue !

Pour finaliser l'inscription, voici ce qu'il vous reste à faire. Je vous joins le dossier d'inscription, le
questionnaire, le projet pédagogique et le règlement intérieur. Merci de les remplir et de me les renvoyer, avec
les pièces demandées dans le dossier, par retour de mail.

Le dossier précise aussi les montants à prévoir : {{creche.montant_adhesion}} pour l'adhésion et
{{creche.montant_garantie_cles}} pour la garantie des clés, ainsi que la façon de les régler.

L'adaptation de {Enfant} est prévue pour le moment le {Adaptation souhaitée}. Je vous confirme la date
définitive dès que votre dossier est complet.

Bien à vous,

{{responsable.signature}}
```

Note pour l'assistant : les liens des documents (dossier, questionnaire, projet pédagogique, règlement) sont
ceux des paramètres `drive.*` ; le questionnaire part en copie au nom de la famille. Ne jamais joindre de
coordonnées bancaires dans ce mail sans que la personne responsable l'ait demandé.
