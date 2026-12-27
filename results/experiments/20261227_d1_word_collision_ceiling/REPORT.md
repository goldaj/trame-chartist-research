# Collisions de mots : un oracle à 96 % sans pouvoir causal

Protocole [préenregistré](PROTOCOL.md) au commit `b61b9ac1870cf4f055e3d23c74b56b44f448c8eb`. 30 ajustements causaux, 60 oracles de données, 3840 oracles permutations (deux critères × 64 permutations × 30 cellules de comparaison), non comptés comme modèles de marché. Deux exécutions identiques, fixture oracle brute 14 configurations de labels et deux cellules. Données Bitstamp D1 2012–21 uniquement. Six fenêtres TRAIN expansif/TEST. Aucune réserve ni promotion.

## Cas 2020/21 (731 jours)

| Longueur | BA causale % | Oracle libre % | Placebo oracle libre p95 % | Oracle support ≥20 % | Origines admissibles | Cellules TEST | Singletons | Origines inédites TRAIN |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 57,362 | 57,362 | 53,777 | 57,362 | 731 | 2 | 0 | 0 |
| 2 | 57,362 | 57,362 | 54,178 | 57,362 | 731 | 4 | 0 | 0 |
| 4 | 52,177 | 57,935 | 57,711 | 57,935 | 714 | 16 | 0 | 0 |
| 8 | 49,355 | 71,534 | 74,215 | 57,362 | 0 | 232 | 42 | 0 |
| 12 | 49,604 | 96,584 | 97,062 | 57,362 | 0 | 673 | 618 | 338 |

Le mot de longueur 12 permet de choisir rétrospectivement la meilleure direction pour presque chaque date : **96,584 %**, contre placebo à cardinalité identique **97,062 %** au 95e centile. Aucun des mots de longueur 8 ou 12 n'a au moins 20 occurrences dans TRAIN ET TEST. Ils ne peuvent donc pas soutenir l'oracle local préfixé, qui revient exactement au LAST57,362 %. Les deux modèles causaux sont sous50 %. Le mot de longueur 4 a des cas admissibles714/731 et un plafond57,935 % seulement ; modèle causal52,177 %, borne Δ−9,013 pp.

## Transport chronologique — BA causale

| Longueur | 2015 | 2016 | 2017 | 2018 | 2019 | 2020/21 |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 44,059 | 46,932 | 46,597 | 44,368 | 51,005 | 57,362 |
| 2 | 45,450 | 46,099 | 46,597 | 51,341 | 48,317 | 57,362 |
| 4 | 48,711 | 53,590 | 49,380 | 51,843 | 49,992 | 52,177 |
| 8 | 47,247 | 55,183 | 52,159 | 51,969 | 55,576 | 49,355 |
| 12 | 49,437 | 55,650 | 53,444 | 48,992 | 53,959 | 49,604 |

En 2016/17, les mots longs battent des LAST faibles, pas de transport en 2019–21. Toutes les fenêtres ont zéro origine admissible pour les deux mots longs. L'oracle libre de longueur 12 est partout entre96,584 % et98,333 % ; aucune fenêtre ne dépasse son placebo désordonné p95. Ces permutations détruisent l'ordre temporel et ne fournissent pas un test de significativité : elles montrent seulement la capacité de mémorisation que la cardinalité seule peut produire. Le vrai plafond conditionnel populationnel reste inconnu. Ne pas confondre l'oracle libre qui sélectionne un expert chaque instant avec une fonction de sélection causale ayant des états récurrents. **L'ajout de détails au mot rend plus facile de décrire un passé unique que de prévoir l'avenir.**

[Code](runner.js) · [Métriques](METRICS.json). TWIN non apparié, réserve fermée, aucun 60 % confirmé.
