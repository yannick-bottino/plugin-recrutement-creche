# Tenir la fiche famille à jour après un rendez-vous

Déclencheur : un RDV (1, 2 ou 3) vient d'être fixé, déplacé ou tenu pour une famille, et une confirmation est partie (ou va partir). Table `{{airtable.table_familles}}`.

## Les champs qui bougent

| Champ | Valeur | Quand |
|---|---|---|
| `Date RDV 1` / `Date RDV 2` / `Date RDV 3` | `AAAA-MM-JJ` | dès que le créneau est confirmé par écrit, pas le jour du rendez-vous |
| `Prochaine action` | entrée datée `[JJ/MM] …` ajoutée à la suite | à chaque étape |
| `Etat` | une valeur qui existe déjà | seulement aux transitions réelles (voir `references/airtable-schema.md`) |

## Règles

- **Le champ du prénom de l'enfant s'appelle `Enfant`**, pas `Prénom enfant` : une formule sur le second nom renvoie une erreur 422 sans dire quel champ est faux. Lire deux fiches non filtrées avant d'écrire la formule.
- **`Prochaine action` est un journal, pas un résumé.** On ajoute une entrée datée séparée par ` | ` : l'information, la preuve (identifiant du message envoyé ou du fil) et l'action suivante. On relit la valeur complète avant l'écriture (l'écriture remplace le champ fourni) et on n'efface pas l'historique.
- **Aucun état inventé.** Les valeurs en service : `Prospect`, `RDV 1`, `RDV 2`, `RDV 3`, `Validé`, `En adaptation`, `Intégré`, `Alumni`, `Suspendu`, `Désisté`, `Non retenu`. Ne jamais créer une option par conversion automatique de type : si une valeur manque, le dire à la personne responsable.
- **Hook vice-trésorerie** : aucun mail à `{{emails.vice_tresorerie}}` pour un simple créneau fixé. Les déclencheurs restent la date d'adaptation (fixée ou modifiée), les impôts, le RIB, et les passages à `Validé`, `En adaptation` ou `Intégré`.
- **Le cas « la famille a répondu oui, rien n'est parti »** : avant d'inscrire une date, vérifier qu'un message envoyé de confirmation existe dans le fil. Un accord de la famille sans notre confirmation est une fiche en attente de notre action, pas un créneau tenu.

## Relecture

Relire la fiche après écriture et afficher `Etat`, `Date RDV n` et la fin de `Prochaine action`. Un code de succès ne prouve rien, la relecture prouve.

## Champs à vérifier avant un mail famille

`Genre`, `Date de naissance`, `Adresse`, `Email Parent 2`, `Tél Parent 1` et `2`, professions des deux parents. Un champ vide ne déclenche jamais un mail séparé : la demande s'intègre au mail en cours (« Au passage, j'en profite pour vous demander … afin de compléter votre fiche »). Fiche complète = aucune question à ajouter, et le dire dans le compte rendu à la personne responsable.
