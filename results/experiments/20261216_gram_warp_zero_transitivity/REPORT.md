# GRAM — Deux formes voisines au tempo ne constituent pas une classe d’égalité

Sur 729 mots ternaires de six cellules, le rapprochement déformable à bande ±1 donne **1 476 paires directement à coût zéro**. Regrouper les mots de proche en proche ajoute **684 paires** de coût non nul, dans des composantes couvrant 390 mots. Le coût maximal entre deux mots d’une même composante vaut 3, alors que chaque arête intermédiaire est à zéro.

Témoin : A = `-1 -1 -1 -1 -1 0`, B = `-1 -1 -1 -1 0 0`, C = `-1 -1 -1 0 0 0`. A↔B et B↔C ont un coût nul ; A↔C coûte 1. Aucune arête de coût zéro ne relie deux séquences différentes après regroupement des répétitions adjacentes.

**Conséquence :** garder le coût de déformation comme relation entre deux tokens, pas comme identifiant canonique à regrouper par transitivité. Si on veut une classe stricte, définir à l’avance une normalisation cohérente ou un témoin qui exige que toutes les paires du groupe satisfassent la règle. Le décodeur J+1 utilise justement une comparaison directe par voisin, pas ce regroupement erroné. Test structurel uniquement, sans score de marché.

[Protocole](PROTOCOL.md) · [Calcul](check.mjs) · [Agrégats](metrics.json).
