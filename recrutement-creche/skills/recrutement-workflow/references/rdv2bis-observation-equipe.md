# RDV 2 bis / observation avant confirmation : famille et équipe

Cas : famille déjà passée par les RDV 1, 2 et 3 (accord de principe après le RDV 3, `Etat` = `RDV 3` ou `Validé`) qui revient pour une observation à la crèche avant la confirmation officielle ou l'adaptation. Parfois appelée « RDV 2 bis ».

## Mail de confirmation à la famille (depuis `{{emails.recrutement}}`)

Reprendre les éléments pratiques du modèle `{{modeles.confirmation_rdv2}}` de la table des modèles (`{{airtable.table_templates}}`) :

- le créneau d'observation, l'adresse `{{creche.adresse}}` et le téléphone `{{creche.telephone}}` ;
- les consignes pratiques d'arrivée et de déroulé, telles qu'elles figurent dans le modèle : ne pas les recopier de mémoire.

**Adapter** : supprimer les références au processus de recrutement (pas de « gardez vos questions pour le RDV 3 », pas de « envoyez-moi un mail pour dire si vous continuez ») : la famille est déjà au-delà de ces étapes. Ton calqué sur le fil (registre `{{style.adresse_familles}}`), signature `{{responsable.signature}}`.

## Événement d'agenda

Observation confirmée : créer l'événement dans l'agenda partagé du recrutement (`{{calendrier.id}}`), jamais dans l'agenda principal. Titre au format de `references/nomenclature-familles.md`. Vérifier l'absence de conflit avant et après création.

## Information de l'équipe : mail à `{{direction.prenom}}`

- Destinataire : `{{direction.prenom}}` (`{{direction.fonction}}`), depuis l'adresse de `{{responsable.prenom}}` (échange interne, pas depuis l'alias recrutement).
- Appeler la famille **« team [prénom de l'enfant] »**, jamais par le nom de famille.
- Rappeler le cadre : accord de principe acquis et **pourquoi ce RDV 2 bis** (par exemple parce que `{{direction.prenom}}` avait demandé la présence d'un parent précis au RDV 2).
- Contexte utile : recommandation éventuelle, professions, mode de garde actuel, entrée visée, lien vers la fiche Airtable.
- Pour un membre de l'équipe sans adresse mail connue, ne jamais inventer une adresse : demander l'adresse ou passer par `{{direction.prenom}}`.

## Libellés Gmail : mail famille arrivé sur l'adresse personnelle

Une famille qui écrit à `{{responsable.email}}` (et non à `{{emails.recrutement}}`) n'est pas libellée automatiquement. Après traitement, ajouter `{{gmail.libelle_candidats}}` et `{{gmail.libelle_recrutement}}` au message reçu, et `{{gmail.libelle_candidats}}` au message de réponse envoyé, pour garder le fil cohérent (règle complète : `references/labels-gmail.md`).

## Mise à jour Airtable

Écrire `Prochaine action` et `Notes famille` en conservant l'existant (une écriture remplace tout le champ : relire la valeur courante, puis ajouter la nouvelle ligne datée).
