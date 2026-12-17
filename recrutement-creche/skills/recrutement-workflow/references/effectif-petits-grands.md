# Effectif présent : combien de petits, combien de grands

Définition métier : « petit » = enfant qui **n'est pas en dernière année de crèche** ; « grand » = enfant en dernière année, qui part à l'école en septembre suivant. Ce n'est pas la catégorie d'âge de la crèche, c'est le critère de **roulement** : c'est lui qui dit combien de places se libèrent et combien d'enfants il faut recruter pour la rentrée suivante.

## Critère objectif

Un enfant né en N entre à l'école maternelle en septembre N+3. Il est donc **en dernière année de crèche pendant l'année scolaire (N+2)-(N+3)**. Pour l'année scolaire AAAA-(AAAA+1), les grands sont les enfants nés en AAAA-2, quel que soit le mois de naissance (un enfant né en novembre entre à l'école comme les autres, en septembre).

## Requête et filtres

Dans la table `{{airtable.table_familles}}` :

1. Filtre : `OR({Etat}='Intégré',{Etat}='En adaptation')`. Ce sont les seuls états qui comptent dans l'effectif physique.
2. **Exclure les fiches dont `Année cible` ne contient pas l'année en cours** : ce sont des enfants partis que personne n'a basculés en `Alumni`.
3. **Dédupliquer** : un même enfant peut avoir deux fiches dont une sans date de naissance. Garder la fiche datée, sinon le compte double.
4. Calculer petits et grands à partir de `Date de naissance`. Ne pas se servir du champ `Catégorie`.

## Le champ `Catégorie` n'est pas pilotable en l'état

Le champ n'est pas recalé au changement d'année scolaire : des enfants déjà partis y portent `Grand` et des enfants réellement en dernière année y portent encore `Petit`. Recalculer par date de naissance. Si la personne veut s'en servir, lui proposer le recalage (liste des fiches à basculer) au lieu de le faire d'office.

## Pièges de comptage

- **Les `Suspendu` ne comptent pas** dans l'effectif présent : ils gardent une trace du dossier, pas une place occupée.
- **Un `Validé` n'est pas encore entré** : ne pas le compter comme présent, même si l'entrée est proche.
- **`Année cible` incomplète** : un enfant `Intégré` qui n'a que l'année précédente est peut-être encore là. Compté comme sorti, il fausse le nombre de grands. Signaler l'ambiguïté, ne pas trancher.
- Contrôle de cohérence : l'effectif présent recoupe le chiffre transmis à la collectivité (`references/commission-creches-mairie.md`) ; si un nouveau calcul s'en écarte, c'est un filtre qui a bougé, pas la crèche.

## Ce que l'équilibre implique pour une admission

À la rentrée suivante, tous les grands partent. Nombre d'entrées nécessaires = `{{creche.capacite}}` places moins (effectif présent moins grands). Exemple fictif : 20 places, 17 présents dont 9 grands, il reste 8 enfants, il faut environ 12 entrées. D'où la question posée à chaque nouvelle famille :

- un enfant qui sera grand à la prochaine rentrée et qui entre en cours d'année n'occupe une place que **dix mois** environ et ne construit pas l'équilibre suivant ;
- un enfant né un an ou plus après les grands reste deux ou trois ans et sert le roulement ;
- un enfant déjà grand pour la rentrée suivante (par exemple 14 mois en octobre, donc 25 mois en septembre suivant) entre lui aussi pour une seule année, même s'il était « petit » au moment du premier contact.

Arbitrage type à remettre à la personne responsable : prendre un grand maintenant remplit une place tout de suite mais réduit la marge de l'année suivante ; attendre privilégie la durée mais risque de perdre la famille. Cet arbitrage est le sien, éventuellement éclairé par l'avis de `{{direction.prenom}}` ({{direction.fonction}}). Si elle le demande, préparer pour `{{direction.prenom}}` un brouillon court : objet « Recrutement : une place pour dix mois, ou attendre la rentrée prochaine ? », les chiffres en tête, les deux branches en puces, une question ouverte, signature `{{responsable.signature}}`.
