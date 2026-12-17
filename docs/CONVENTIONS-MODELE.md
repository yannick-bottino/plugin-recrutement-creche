# Conventions du plugin

Le plugin sert n'importe quelle crèche. Les fichiers de `recrutement-creche/` contiennent des espaces réservés
`{{section.cle}}`. Ils ne sont jamais remplacés dans les fichiers : au début de chaque tâche, l'assistant lit la
table Airtable `Paramètres` de la crèche (skill `configuration`, section A) et utilise ses valeurs.

## 1. Dictionnaire des paramètres

Le dictionnaire unique est `recrutement-creche/skills/configuration/references/parametres.md` : clé, sens,
question à poser, exemple, source et portée. Syntaxe exacte : `{{section.cle}}`, sans espace, en minuscules.
Une nouvelle clé s'ajoute d'abord à ce dictionnaire (les tests le vérifient). Jamais de clé dans un
frontmatter de skill ou de commande : il n'est pas remplacé et sert au déclenchement.

## 2. Règles d'anonymisation

1. **Identité de la personne qui utilise le plugin.** Son prénom, son nom, son adresse mail et ses
   tournures personnelles (« correction de X du… », « règle de X ») n'apparaissent jamais en dur. On écrit
   `{{responsable.prenom}}` quand la personne doit être nommée, sinon « la personne responsable » ou rien.
   Une consigne reste une consigne : « Décision de X du 29/10 : le point part tous les mois » devient
   « Le point part tous les mois ».
2. **Crèche.** Le nom de la crèche, son domaine mail et ses libellés Gmail passent par les paramètres.
3. **Tiers réels.** Aucun nom réel de famille, d'enfant, de parent, de salarié, de partenaire, d'élu ou
   d'agent public. Aucune adresse mail de tiers, aucun téléphone réel. Si un exemple aide à comprendre une
   règle, on utilise **uniquement** ces familles fictives :
   `Léo (Camille/Sami) Durand`, `Inès (Julie/Marc) Petit`, `Adam (Sarah/Tom) Bernard`,
   `Lina (Aïcha/Karim) Moreau`, `Jules (Emma/Hugo) Laurent`. Mails fictifs : `parent@example.com`.
4. **Historique et état des dossiers.** On supprime les sections « État au JJ/MM/AAAA », les récits de
   session (« Leçon du 20/10/2026 », « cas réel du 06/10 », « session du 07/09 ») et les listes de
   dossiers en cours. **On garde la règle métier** qu'ils illustrent, écrite au présent et de façon
   générale. Les années de promo deviennent `AAAA-AAAA` ou « la promo en cours de recrutement ».
5. **Identifiants techniques.** Aucun ID réel : `app…`, `tbl…`, `fld…`, `viw…`, `rec…`, `Label_…`, ID Drive,
   ID d'agenda. Base et tables passent par les paramètres. Les champs Airtable sont désignés par leur
   **nom** (`{Etat}`, `{Email Parent 1}`), jamais par un `fld…`. Les libellés Gmail par leur nom paramétré.
6. **Données sensibles.** Aucune information fiscale, bancaire ou de santé sur une personne réelle.

## 3. Règles de portabilité (Claude, Codex, ChatGPT)

1. **Pas de nom d'outil propre à une plateforme.** Pas de nom de fonction d'un connecteur, d'outil en ligne de
   commande, de délégation ou de terminal. On décrit l'action : « lister les fiches de la table familles avec la
   formule de filtre… », « créer un brouillon de réponse dans le fil Gmail », « ajouter le libellé… ».
   Une formule Airtable (`filterByFormula`) reste valable : elle est commune à tous les connecteurs.
2. **Pas de runtime particulier.** Pas d'agent hébergé, de serveur, de chemin de fichier local, de dossier de
   configuration, de tâche planifiée, de synchronisation de dépôt, de sous-agents ni de délégation à un autre
   assistant.
3. **Brouillon d'abord.** Le plugin crée des **brouillons**. Il n'envoie un mail qu'après la validation
   explicite de la personne responsable dans la conversation. Toute recette d'envoi automatique ou
   programmé disparaît ou devient « préparer le brouillon, la personne envoie ».
4. **Pièges techniques.** On garde un piège s'il vaut pour tout connecteur (ex. `Année cible` est un
   `multipleSelects`, donc une liste ; un PATCH Airtable remplace tout le champ ; un lien Drive envoyé à une
   famille doit être partagé « toute personne disposant du lien »). On supprime les pièges propres à un
   outil en ligne de commande (encodage des paramètres, décodage des pièces jointes, jeton OAuth, envoi de fichier en plusieurs parties).
5. **Références croisées.** Un fichier en cite un autre par son chemin relatif
   (`references/relance-famille.md`). Ne renommer aucun fichier de `references/` sans le signaler.

## 4. Règles de rédaction

1. Français, accents conservés, phrases courtes, voix active.
2. **Aucun tiret cadratin ni demi-cadratin** (caractères U+2014 et U+2013) : virgule, deux-points, parenthèses ou point.
3. Pas d'emoji décoratif. Sont admis les marqueurs qui portent une information : pastilles des tableaux
   d'effectifs (🟢🔵🟡🟠⚪❌) et statuts des rapports de vérification (✅ ⏳ ❌ 🔴).
4. Un fichier vidé de son contenu réel qui ne porte plus aucune règle se supprime (`git rm`) et se signale.
5. Les règles « obligatoire / jamais » restent fermes : on ne dilue pas un garde-fou.
