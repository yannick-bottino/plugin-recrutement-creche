# Dictionnaire des paramètres

Chaque paramètre est une ligne de la table Airtable **Paramètres** : colonne `Clé` (exactement comme
ci-dessous), colonne `Valeur`, colonne `Description` (reprendre « Ce que c'est »). Dans les skills et les
commandes, la notation `{{clé}}` désigne la valeur de cette ligne.

Colonne « Source » :
- **question** : demander à la personne ;
- **détecté** : trouver avec les connecteurs, puis faire confirmer ;
- **créé** : créer pendant la configuration (après accord), puis enregistrer l'identifiant.

Colonne « Portée » : **crèche** (stable d'une année sur l'autre) ou **responsable** (change à la passation).

Une valeur inconnue s'enregistre `A_RENSEIGNER`. Le plugin fonctionne quand même : quand une tâche a besoin
d'une valeur `A_RENSEIGNER`, il la demande et propose de l'enregistrer.

## 1. La personne responsable

| Clé | Ce que c'est | Question | Exemple | Source | Portée |
|---|---|---|---|---|---|
| `responsable.prenom` | Prénom de la personne qui gère le recrutement | Quel est ton prénom ? | Camille | question | responsable |
| `responsable.nom` | Nom de famille | Et ton nom de famille ? | Martin | question | responsable |
| `responsable.fonction` | Fonction dans la crèche | Quel est ton rôle dans la crèche ? | responsable recrutement | question | responsable |
| `responsable.email` | Compte Gmail connecté au plugin | (lire le compte du connecteur Gmail) | camille@example.org | détecté | responsable |
| `responsable.signature` | Signature des mails, sur plusieurs lignes | Quelle signature mettre en bas des mails ? (proposer : prénom, fonction, nom de la crèche, alias recrutement) | Camille / Responsable recrutement, Crèche Les Lucioles | question | responsable |
| `style.adresse_familles` | Registre avec les familles : `tutoiement` ou `vouvoiement` | Tu tutoies ou tu vouvoies les familles dans les mails ? | vouvoiement | question | crèche |

## 2. La crèche

| Clé | Ce que c'est | Question | Exemple | Source | Portée |
|---|---|---|---|---|---|
| `creche.nom` | Nom complet | Quel est le nom complet de la crèche ? | Crèche Les Lucioles | question | crèche |
| `creche.nom_court` | Nom court | Et son nom court, celui de tous les jours ? | Les Lucioles | question | crèche |
| `creche.type` | Type de structure | Quel type de structure ? (crèche parentale, associative, municipale…) | crèche parentale | question | crèche |
| `creche.ville` | Ville ou arrondissement | Dans quelle ville ou quel arrondissement ? | Paris 11e | question | crèche |
| `creche.adresse` | Adresse postale (lieu du RDV 2) | Quelle est l'adresse de la crèche ? | 1 rue Exemple, 75011 Paris | question | crèche |
| `creche.telephone` | Téléphone de la crèche | Un numéro de téléphone à donner aux familles ? | 01 00 00 00 00 | question | crèche |
| `creche.site_web` | Site web | La crèche a-t-elle un site web ? | https://lucioles.example.org | question | crèche |
| `creche.capacite` | Nombre de places | Combien de places compte la crèche ? | 20 | question | crèche |
| `creche.age_minimum` | Âge minimum à l'entrée | À partir de quel âge un enfant peut-il entrer ? | 10 mois | question | crèche |
| `creche.fuseau` | Fuseau horaire | (proposer le fuseau de la ville, faire confirmer) | Europe/Paris | détecté | crèche |
| `creche.fermeture_estivale` | Fermeture d'été | Quand la crèche ferme-t-elle l'été ? | août | question | crèche |
| `creche.montant_adhesion` | Montant du virement d'adhésion | Quel est le montant de l'adhésion ? | 50 € | question | crèche |
| `creche.montant_garantie_cles` | Montant de la garantie des clés | Y a-t-il une garantie pour les clés, de combien ? | 150 € | question | crèche |

## 3. Les adresses mail de la crèche

| Clé | Ce que c'est | Question | Exemple | Source | Portée |
|---|---|---|---|---|---|
| `emails.recrutement` | Alias d'envoi des mails de recrutement | Depuis quelle adresse partent les mails de recrutement ? (regarder les alias d'envoi du compte Gmail) | recrutement@lucioles.example.org | détecté | crèche |
| `emails.tresorerie` | Alias trésorerie | Quelle est l'adresse de la trésorerie ? | tresorerie@lucioles.example.org | question | crèche |
| `emails.vice_tresorerie` | Alias vice-trésorerie (facturation, pièces fiscales) | Et celle de la vice-trésorerie, s'il y en a une ? | vice-tresorerie@lucioles.example.org | question | crèche |
| `emails.cuisine` | Expéditeur du menu de la semaine | Qui envoie le menu de la semaine ? | cuisine@lucioles.example.org | question | crèche |
| `emails.secretariat` | Alias secrétariat | Une adresse de secrétariat ? | secretariat@lucioles.example.org | question | crèche |

## 4. L'équipe et la trésorerie

| Clé | Ce que c'est | Question | Exemple | Source | Portée |
|---|---|---|---|---|---|
| `direction.prenom` | Prénom de la direction | Comment s'appelle la personne qui dirige l'équipe (prénom) ? | Alex | question | crèche |
| `direction.fonction` | Intitulé de sa fonction | Quel est son titre ? | directeur technique | question | crèche |
| `direction.jour_absence` | Jour où la direction n'est pas là (pas d'observation ni d'adaptation ce jour-là) | Y a-t-il un jour où elle n'est jamais là ? | lundi | question | crèche |
| `tresorerie.jour_mandat` | Jour du mois où le prélèvement est lancé | Quel jour du mois la trésorerie lance-t-elle les prélèvements ? | 26 | question | crèche |
| `tresorerie.debut_facturation` | Début de la facturation d'un nouvel enfant | À partir de quand un nouvel enfant est-il facturé ? | 4e jour d'adaptation | question | crèche |
| `collectivite.nom` | Collectivité qui gère la commission d'attribution | La crèche passe-t-elle par une commission de la mairie ? Laquelle ? | Mairie du 11e arrondissement | question | crèche |
| `collectivite.email_commission` | Mail de cette commission | Quelle est son adresse mail ? | commission@example.org | question | crèche |

## 5. Les rendez-vous

| Clé | Ce que c'est | Question | Exemple | Source | Portée |
|---|---|---|---|---|---|
| `rdv.lien_visio` | Lien de visio des RDV 1 et 3 | Quel lien de visio utilisez-vous pour les rendez-vous à distance ? | https://meet.example.org/recrutement | question | crèche |
| `rdv.horaire_visio` | Horaire habituel des visios | À quelle heure ont lieu les visios ? | 21h | question | crèche |
| `rdv.horaire_observation` | Créneau de la matinée d'observation (RDV 2) | Sur quel créneau les familles viennent-elles observer ? | 10h30 à 11h30 | question | crèche |
| `rdv.lien_reservation_rdv2` | Lien de réservation en ligne du RDV 2 | Les familles réservent-elles leur créneau en ligne ? Quel lien ? | https://cal.example.org/rdv2 | question | crèche |
| `calendrier.id` | Agenda Google partagé des rendez-vous | (lister les agendas, faire choisir ou proposer d'en créer un « Recrutement ») | identifiant de l'agenda | détecté | crèche |

## 6. Les outils

| Clé | Ce que c'est | Question | Exemple | Source | Portée |
|---|---|---|---|---|---|
| `airtable.base_id` | Base Airtable du recrutement | (trouver ou créer la base) | appXXXXXXXXXXXXXX | détecté ou créé | crèche |
| `airtable.table_familles` | Table des familles (nom ou identifiant) | | Familles | détecté ou créé | crèche |
| `airtable.table_templates` | Table des modèles de mails | | Templates Mails | détecté ou créé | crèche |
| `gmail.libelle_recrutement` | Libellé des mails de recrutement | (chercher un libellé existant, sinon proposer de le créer) | Crèche/Recrutement | détecté ou créé | crèche |
| `gmail.libelle_candidats` | Sous-libellé des familles candidates | | Crèche/Recrutement/Candidats | détecté ou créé | crèche |
| `gmail.libelle_refus` | Sous-libellé refus et désistements | | Crèche/Recrutement/Refus & Abandons | détecté ou créé | crèche |
| `gmail.libelle_evenements` | Sous-libellé événements (portes ouvertes…) | | Crèche/Recrutement/Event | détecté ou créé | crèche |
| `gmail.libelle_menus` | Libellé des menus de la semaine | | Crèche/Menus | détecté ou créé | crèche |
| `drive.dossier_familles` | Dossier Drive des dossiers familles (un sous-dossier par promo, puis par enfant) | | identifiant de dossier | détecté ou créé | crèche |
| `drive.dossier_modeles_inscription` | Dossier des modèles du dossier d'inscription (PDF à envoyer) | | identifiant de dossier | détecté ou créé | crèche |
| `drive.dossier_modeles_modifiables` | Sous-dossier des sources modifiables de ces modèles | | identifiant de dossier | détecté ou créé | crèche |
| `drive.depliant` | Dépliant de présentation de la crèche | Avez-vous un dépliant de présentation ? Où est-il ? | identifiant de fichier | détecté | crèche |
| `drive.projet_pedagogique` | Projet pédagogique | Où est le projet pédagogique ? | identifiant de fichier | détecté | crèche |
| `drive.suivi_dossiers` | Google Sheet de suivi des pièces des dossiers | | identifiant de fichier | détecté ou créé | crèche |
| `drive.fiche_contacts` | Fiche contacts de l'année (annuaire des familles) | | identifiant de fichier | détecté | crèche |
| `drive.questionnaire_modele` | Questionnaire famille modèle (enquête CAF) à copier pour chaque famille | | identifiant de fichier | détecté | crèche |

## 7. Les modèles de mails

Chaque valeur est le `Nom du template` exact du modèle dans la table `{{airtable.table_templates}}`. Les noms standard ci-dessous valent pour une base créée par le plugin ; une crèche qui avait déjà ses modèles garde les siens (voir `SKILL.md`, section B, étape 2).

| Clé | Ce que c'est | Question | Exemple | Source | Portée |
|---|---|---|---|---|---|
| `modeles.premier_contact` | Modèle du premier contact (réponse à une nouvelle demande) | (rapprocher des modèles existants, voir configuration) | Mail RDV 1 (premier contact) | détecté ou créé | crèche |
| `modeles.confirmation_rdv1` | Modèle de confirmation du RDV 1 | (rapprocher des modèles existants, voir configuration) | Confirmation RDV 1 | détecté ou créé | crèche |
| `modeles.reservation_rdv2` | Modèle du mail de réservation du RDV 2 | (rapprocher des modèles existants, voir configuration) | Mail réservation RDV 2 | détecté ou créé | crèche |
| `modeles.confirmation_rdv2` | Modèle de confirmation du RDV 2 | (rapprocher des modèles existants, voir configuration) | Confirmation RDV 2 | détecté ou créé | crèche |
| `modeles.confirmation_rdv3` | Modèle de confirmation du RDV 3 | (rapprocher des modèles existants, voir configuration) | Confirmation RDV 3 | détecté ou créé | crèche |
| `modeles.confirmation_inscription` | Modèle du mail de confirmation d'inscription | (rapprocher des modèles existants, voir configuration) | Mail confirmation inscription | détecté ou créé | crèche |
