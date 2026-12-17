# Contribuer

Ce guide s'adresse à toute personne qui veut améliorer le plugin : corriger un mail type, ajouter une question
de configuration, clarifier une procédure. Vous n'avez pas besoin de savoir programmer. Un assistant IA (Claude ou
Codex) fait le travail technique, vous décidez de ce qui change.

## Le principe

Le plugin est publié depuis la branche `main`. Les utilisateurs de l'application Claude la synchronisent
automatiquement : tout ce qui arrive dans `main` arrive chez toutes les crèches. Pour cette raison :

1. **On ne modifie jamais `main` directement.**
2. On travaille sur une **branche** : une copie de travail, sans effet sur les autres.
3. On ouvre une **pull request** : une demande de fusion, que quelqu'un relit.
4. Une **vérification automatique** se lance sur la pull request. Elle doit être verte.
5. La **fusion** publie la nouvelle version chez tout le monde.

```text
 Votre idée  ->  branche  ->  pull request  ->  vérification  ->  relecture  ->  fusion dans main
                                                  (automatique)                  (publication)
```

## Deux voies

### Voie A : vous êtes collaborateur du dépôt

Le propriétaire vous a donné le droit d'écriture (voir [Pour le propriétaire du dépôt](#pour-le-propriétaire-du-dépôt)).
Vous travaillez directement dans le dépôt, sur une branche, et vous ouvrez la pull request vers `main`.

### Voie B : vous faites un fork

Un fork est votre propre copie du dépôt, sous votre compte GitHub. Vous y faites ce que vous voulez sans demander
d'accord à personne.

1. Sur la page GitHub du dépôt, cliquez sur le bouton **Fork**.
2. Demandez à votre assistant de cloner votre fork, puis de lancer :

   ```text
   python outils/renommer_depot.py proprietaire/nom-du-depot
   ```

   Remplacez `proprietaire/nom-du-depot` par l'adresse de votre fork. Cette commande remplace l'adresse du dépôt
   d'origine dans tous les fichiers (README, INSTALLER, manifestes) et reconstruit les fichiers à télécharger.
   Ainsi, l'installation du plugin pointe vers votre fork. Ajoutez `--simuler` pour voir les changements sans
   rien écrire.
3. Faites vos améliorations, vérifiez, publiez dans votre fork.
4. Si vous voulez que votre amélioration profite à tout le monde, ouvrez une pull request du fork vers le dépôt
   d'origine. Pensez alors à ne pas inclure le renommage d'adresse dans cette pull request.

## Les outils

| Outil | Comment l'utiliser |
|---|---|
| Claude Code, terminal ou application | Ouvrez un dossier de travail, collez le prompt. Claude clone le dépôt, modifie, teste, ouvre la pull request. |
| claude.ai/code | Connectez GitHub à votre compte, choisissez le dépôt, collez le prompt. Rien à installer. |
| Codex | Même principe : ouvrez le dépôt, collez le prompt. Codex lit `AGENTS.md`, qui reprend les mêmes règles que `CLAUDE.md`. |

Dans tous les cas, l'assistant doit lire `CLAUDE.md` (ou `AGENTS.md`) et `docs/CONVENTIONS-MODELE.md` avant de
modifier quoi que ce soit.

## Prompts prêts à copier

Remplacez ce qui est entre crochets. Si votre dépôt est un fork, remplacez aussi l'adresse du dépôt.

### Améliorer quelque chose (prompt générique)

```text
Clone le dépôt yannick-bottino/plugin-recrutement-creche et lis CLAUDE.md et docs/CONVENTIONS-MODELE.md.
Crée une branche de travail (jamais de modification directe de main).
Applique cette amélioration : [décrire ce que vous voulez changer et pourquoi].
Reconstruis les fichiers à télécharger avec python outils/construire.py, puis lance python -m pytest tests.
Si le dossier recrutement-creche/ a changé, monte la version dans les deux manifestes
(recrutement-creche/.claude-plugin/plugin.json et recrutement-creche/.codex-plugin/plugin.json)
et dans le catalogue .claude-plugin/marketplace.json.
Ouvre une pull request vers main et explique le changement en langage simple.
```

### Corriger un modèle de mail

```text
Clone le dépôt yannick-bottino/plugin-recrutement-creche et lis CLAUDE.md et docs/CONVENTIONS-MODELE.md.
Crée une branche. Trouve le modèle de mail « [nom du mail, par exemple confirmation du RDV 1] » dans
recrutement-creche/ et corrige-le ainsi : [ce qui doit changer : ton, formulation, information manquante].
Garde toutes les valeurs propres à la crèche sous la forme {{section.cle}}, sans rien écrire en dur.
N'invente aucune donnée réelle. Reconstruis les fichiers à télécharger, lance les tests, monte la version
(deux manifestes et catalogue Claude), puis ouvre une pull request en montrant le mail avant et après.
```

### Ajouter un paramètre

```text
Clone le dépôt yannick-bottino/plugin-recrutement-creche et lis CLAUDE.md et docs/CONVENTIONS-MODELE.md.
Crée une branche. Ajoute un paramètre pour [ce que la crèche doit pouvoir régler, par exemple
l'adresse de l'accueil]. Il s'écrit {{section.cle}} dans les skills et les commandes. Ajoute-le dans le
dictionnaire recrutement-creche/skills/configuration/references/parametres.md avec la question à poser.
Dans chaque skill ou commande qui l'utilise, vérifie que le bloc « Paramètres » renvoie au skill configuration.
Jamais de {{...}} dans un frontmatter. Reconstruis les fichiers à télécharger, lance les tests, monte la version
(deux manifestes et catalogue Claude), puis ouvre une pull request.
```

### Relire la pull request d'un autre contributeur

```text
Relis la pull request [numéro ou lien] du dépôt yannick-bottino/plugin-recrutement-creche.
Lis d'abord CLAUDE.md. Vérifie : aucune donnée réelle de famille, d'enfant ou de salarié, aucun identifiant réel ;
aucune valeur propre à une crèche en dur (tout passe par {{section.cle}}, présent dans parametres.md) ;
le plugin prépare des brouillons et n'envoie rien sans accord ; aucun tiret cadratin ni demi-cadratin ;
version montée dans les deux manifestes et le catalogue Claude si recrutement-creche/ a changé ;
fichiers à télécharger à jour. Résume le changement en langage simple, liste les problèmes trouvés
et dis si tu recommandes la fusion.
```

## Ce que vérifie la machine

À chaque pull request vers `main` (et à chaque fusion), le contrôle automatique nommé `verifier` lance :

1. **Les tests** (`python -m pytest tests`) : structure du plugin, paramètres déclarés dans le dictionnaire,
   versions alignées, absence de données réelles, de tirets cadratins et d'identifiants.
2. **Les fichiers à télécharger** (`python outils/construire.py --verifier`) : l'archive du plugin et le pack
   « ChatGPT sans plugin » doivent correspondre au dossier `recrutement-creche/`.
3. **La validation du plugin** par la ligne de commande de Claude Code (`claude plugin validate`), pour le
   catalogue et pour le plugin.

Si la vérification échoue :

1. Ouvrez la pull request, onglet **Checks** (ou le détail du contrôle en rouge), et copiez le message d'erreur.
2. Collez-le à votre assistant avec la consigne : « Corrige cette erreur sur la branche de la pull request,
   relance les tests, et pousse la correction. »
3. Le plus fréquent : les fichiers à télécharger ne sont pas à jour. La commande
   `python outils/construire.py` règle le problème.

## Règles non négociables

- Aucune donnée réelle de famille, d'enfant ou de salarié, aucun identifiant réel (Airtable, Gmail, Drive).
- Aucune valeur propre à une crèche ou à une personne en dur : tout passe par `{{section.cle}}`, déclaré dans
  `recrutement-creche/skills/configuration/references/parametres.md`.
- Le plugin prépare des brouillons. Il n'envoie rien sans accord explicite.
- Pas de tiret cadratin ni demi-cadratin.
- À chaque publication, la version est montée dans les deux manifestes et dans le catalogue Claude.

Le détail et les autres règles d'écriture sont dans `CLAUDE.md` et `docs/CONVENTIONS-MODELE.md`.

## Publier une version

Publier, c'est fusionner la pull request dans `main`. Une fois la vérification verte et la relecture faite, un
collaborateur autorisé clique sur **Merge pull request**. Si `recrutement-creche/` a changé, la version doit avoir
été montée avant : sans cela, les applications ne voient pas de nouveauté.

Ensuite, chaque utilisateur reçoit la nouvelle version ainsi :

| Application | Comment recevoir la nouvelle version |
|---|---|
| Application Claude | Automatique si **Sync automatically** est activé sur le catalogue. Sinon, bouton **Check for updates** sur le catalogue. |
| Claude Code | `claude plugin marketplace update recrutement-creche`, puis nouvelle conversation. |
| Codex | Depuis l'écran des plugins de Codex. |
| ChatGPT avec plugins | Importer de nouveau le dernier `recrutement-creche.zip`. |
| ChatGPT sans plugins | Remplacer les fichiers du projet par ceux du dernier `telechargements/chatgpt-sans-plugin/`. |

Les paramètres de chaque crèche ne bougent pas lors d'une mise à jour : ils sont dans sa table Airtable
« Paramètres », pas dans le plugin.

## Pour le propriétaire du dépôt

### Ajouter un collaborateur

Sur GitHub, ouvrez le dépôt, puis **Settings**, **Collaborators**, **Add people**. Saisissez le compte GitHub de la
personne et choisissez le droit **Write**. Elle reçoit une invitation à accepter. Si le libellé a changé, cherchez
la section des collaborateurs dans les réglages du dépôt.

### Protéger `main`

Pour qu'aucune modification n'arrive dans `main` sans relecture ni vérification :

1. **Settings**, puis **Branches** (ou **Rules**, selon l'interface), puis ajoutez une règle pour la branche `main`.
2. Cochez l'exigence d'une **pull request avant fusion** (option « Require a pull request before merging »).
3. Cochez l'exigence que les **contrôles de statut réussissent** (« Require status checks to pass ») et choisissez
   le contrôle `verifier`. Il n'apparaît dans la liste qu'après avoir tourné au moins une fois.

Cette protection est disponible sur un dépôt public. Sur un dépôt privé avec une offre GitHub gratuite, elle peut
ne pas l'être (non vérifié) : dans ce cas, convenez avec les collaborateurs de ne jamais pousser sur `main`, ou
passez le dépôt en public. Les règles du dépôt à ce sujet sont dans `CLAUDE.md`.
