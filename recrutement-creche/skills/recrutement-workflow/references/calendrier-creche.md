# Contraintes calendrier de la crèche

Le calendrier annuel officiel de la crèche (fermetures, journées pédagogiques, assemblées) est envoyé aux parents en début d'année et déposé sur le Drive des parents. Le consulter chaque fois qu'une famille demande une date de fermeture, sans jamais la citer de mémoire.

## Fermeture estivale

La crèche est fermée pendant la période suivante : `{{creche.fermeture_estivale}}`. Aucun RDV 2 (observation) ni RDV 3 (visio de décision) ne peut avoir lieu pendant cette fermeture.

Impact sur le pipeline :
- Les familles qui cherchent une entrée à la rentrée ou juste après doivent faire leurs RDV 2 et 3 soit avant la fermeture, soit après la réouverture.
- Un RDV 3 juste avant la fermeture est une échéance clé pour les familles au calendrier serré.

## Adaptation

L'adaptation dure environ deux semaines, en douceur et de façon progressive. Elle est calée en fonction de l'arrivée des autres familles (`{{direction.prenom}}`, {{direction.fonction}}, communique le planning détaillé).

Règles qui en découlent :

- **Pas de démarrage le {{direction.jour_absence}}** : `{{direction.prenom}}` n'est pas présent ce jour-là et tient à assister aux observations.
- **On ne fait pas démarrer deux adaptations la même semaine**, et une adaptation ne doit pas chevaucher la fermeture des fêtes de fin d'année. Le dernier démarrage propre est celui qui laisse deux semaines complètes avant la fermeture ; sinon, c'est janvier après la réouverture.

## Fermeture des fêtes : l'échéance d'une entrée en janvier

Pour une entrée en janvier, la date d'adaptation et les pièces de trésorerie doivent être chez la vice-trésorerie (`{{emails.vice_tresorerie}}`) le **dernier jour ouvré avant la fermeture**, car son mandat de prélèvement se lance le {{tresorerie.jour_mandat}} du mois et ce jour tombe pendant la fermeture. À confirmer avec elle chaque année (délai de sa plateforme) et à inscrire dans le document de passation. Détail de la contrainte : `references/mails-tresorerie-et-verification-envois.md`.

## Créneaux RDV 2

Toujours {{rdv.horaire_observation}}, en semaine sauf le {{direction.jour_absence}}, à `{{creche.adresse}}`.

## Créneaux RDV 1 et RDV 3

En soirée, à partir de `{{rdv.horaire_visio}}`, en visio sur `{{rdv.lien_visio}}`. Durée : environ 1h à 1h30.

## Dates à connaître dans le calendrier annuel

À relever dans le calendrier de l'année en cours avant de proposer une date : rentrée, fermeture des fêtes (dates de fermeture et de réouverture), journées pédagogiques (crèche fermée), ponts, début de la fermeture d'été, assemblées générales, réunions pédagogiques, journées de grand ménage. Ne jamais proposer un RDV 2 ou une adaptation un jour de fermeture.
