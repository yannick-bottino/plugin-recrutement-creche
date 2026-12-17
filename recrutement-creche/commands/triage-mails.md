---
description: Triage en lot de tous les mails de recrutement non lus
---

> **Paramètres.** Avant toute action, charger les paramètres de la crèche avec le skill `configuration`
> (section A). Chaque `{{clé}}` de ce fichier désigne une valeur de la table Airtable `Paramètres`. Si le
> plugin n'est pas encore configuré, proposer de lancer la configuration.

Applique le skill recrutement-workflow (classification des mails, croisement Airtable et Gmail, nomenclature des familles).

## Étape 1. Récupérer les mails non lus

Chercher dans Gmail les messages non lus portant le libellé `{{gmail.libelle_recrutement}}`. Si Gmail est inaccessible, le dire à {{responsable.prenom}} et proposer le mode unitaire : `/recrutement-creche:traiter-mail` avec le contenu du mail collé.

## Étape 2. Classifier et résumer

Lire chaque mail et relever : expéditeur (nom et email), objet, date, type (`nouvelle_demande`, `reponse_rdv1`, `reponse_rdv2`, `reponse_rdv3`, `question_generale`, `hors_scope`) et famille identifiée dans la table des familles, ou « nouvelle famille ». Appliquer d'abord la détection d'urgence du skill : un mail urgent passe en `[URGENT]`, sans action automatique.

Présenter un tableau de triage :

| # | Date | Expéditeur | Objet | Type | Famille | Action recommandée |
|---|------|-----------|-------|------|---------|-------------------|
| 1 | 18/03 | parent@example.com | Inscription crèche | nouvelle_demande | Nouvelle famille | Répondre + créer la fiche |
| 2 | 19/03 | parent@example.com | Re: RDV visio | reponse_rdv1 | Léo (Camille/Sami) | Confirmer RDV 1 + mettre à jour la fiche |
| 3 | 20/03 | newsletter | Offre formation | hors_scope | - | Ignorer |

## Étape 3. Validation

Demander à {{responsable.prenom}} de choisir : « Traite 1, 2 », « Traite tous sauf 3 » ou « Traite tous ». Elle ou il peut aussi corriger le type ou l'action recommandée avant de valider.

## Étape 4. Exécution séquentielle

Pour chaque mail validé, suivre le workflow de `/recrutement-creche:traiter-mail` à partir de la classification (le contenu est déjà chargé). Le brouillon de chaque mail est créé au moment où il est présenté, mail par mail, et ne part qu'après « envoie ». Entre deux mails, afficher un résumé court de l'action.

À la fin, un récapitulatif global :

| # | Famille | Brouillon Gmail | Fiche Airtable | Statut |
|---|---------|-----------------|----------------|--------|
| 1 | Inès (Julie/Marc) | Créé | Créée (Prospect) | OK |
| 2 | Léo (Camille/Sami) | Créé | Mise à jour (RDV 1) | OK |

## Erreurs

Si un mail échoue : afficher l'erreur, passer au suivant, inclure l'échec dans le récapitulatif. Ne jamais interrompre tout le lot pour un seul échec.
