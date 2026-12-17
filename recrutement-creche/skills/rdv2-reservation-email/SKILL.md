---
name: rdv2-reservation-email
description: >-
  Préparer le brouillon du mail qui propose à une famille de réserver son
  créneau de RDV 2 (observation à la crèche) via le lien de réservation en
  ligne. À utiliser après le RDV 1, quand la famille confirme vouloir
  continuer et passer à l'étape 2.
---

# RDV 2 : mail de réservation de créneau

> **Paramètres.** Avant toute action, charger les paramètres de la crèche avec le skill `configuration`
> (section A). Chaque `{{clé}}` de ce fichier désigne une valeur de la table Airtable `Paramètres`. Si le
> plugin n'est pas encore configuré, proposer de lancer la configuration.

## Quand l'utiliser

Une famille a terminé le RDV 1 (visio d'information) et confirme sa volonté de continuer. Il faut lui envoyer le lien pour qu'elle choisisse elle-même son créneau d'observation.

Le plugin rédige le mail, le présente dans la conversation et crée le brouillon dans le bon fil Gmail. Il ne l'envoie qu'après un accord explicite (« envoie ») de {{responsable.prenom}}. Si la plateforme ne permet pas l'envoi, {{responsable.prenom}} envoie elle-même depuis Gmail.

## Modèle de mail

Le modèle `{{modeles.reservation_rdv2}}` est stocké dans la table des modèles de mails de la base de recrutement (`{{airtable.table_templates}}`). Le modèle de la base fait toujours foi : le relire à chaque rédaction. Le texte ci-dessous est un repli, utilisé seulement si le modèle est introuvable ; dire alors explicitement que le modèle n'a pas été trouvé et proposer de refaire le rapprochement des modèles (skill `configuration`) ou d'ajouter le modèle.

**Objet :** `RDV 2 - Créneau d'observation à la crèche`

**Corps :**

```
Bonjour {Parent 1},

Comme promis, voici le lien pour choisir votre créneau pour l'heure
d'observation à la crèche (RDV 2) :

{{rdv.lien_reservation_rdv2}}

C'est de {{rdv.horaire_observation}} à l'adresse suivante : {{creche.adresse}}.
Venez tous les trois avec {Enfant} !

Une fois votre créneau choisi, je valide avec les professionnels de la
crèche et je vous confirme la date définitive et les modalités. Ils seront
prévenus de votre venue et vous accueilleront sur place.

À très vite,

{{responsable.signature}}
```

## Lien de réservation

Le lien est toujours `{{rdv.lien_reservation_rdv2}}`. Ne jamais le modifier.

## Process

1. Charger le modèle depuis Airtable et remplacer les espaces réservés : `{Parent 1}` par le prénom du parent destinataire, `{Enfant}` par le prénom de l'enfant.
2. Adapter le ton au fil existant (tutoiement ou vouvoiement, signature).
3. Passer la checklist pré-envoi du skill recrutement-workflow, puis présenter le texte à {{responsable.prenom}}.
4. Créer un **brouillon de réponse dans le fil Gmail** de la famille, depuis l'adresse `{{emails.recrutement}}`. Ne pas l'envoyer avant l'accord explicite (« envoie »).
5. Mettre à jour la fiche Airtable (lire la valeur actuelle, concaténer, puis écrire, car une écriture remplace tout le champ) :
   - `Prochaine action` : « Mail de réservation du RDV 2 préparé le [date]. En attente du choix de créneau. »
   - `Notes famille` : ajouter un bloc daté.
   - `Retour RDV 1` : « OK » si ce n'est pas déjà fait.
6. Ajouter au mail le libellé `{{gmail.libelle_candidats}}`.
