# H1-901 · VENUECHANCE

**Les classes coïncident environ deux fois plus souvent quand on aligne réellement les fenêtres des deux places.** On a repris le cache de H1-897 sur ses deux semaines, sans choisir de nouvelle heure. Les quatre classes sont corps négatif/positif et mèche négative/positive.

| Fenêtres | N | Accord observé | Attendu selon les fréquences | Kappa | Même heure, dates différentes |
|---|---:|---:|---:|---:|---:|
| Tolérantes, total | 279 | 53,05 % | 26,46 % | 0,362 | 27,61 % |
| Strictes, total | 248 | 52,82 % | 26,53 % | 0,358 | 27,17 % |
| Tolérantes, avril 2019 | 113 | 48,67 % | 28,95 % | 0,278 | 31,42 % |
| Tolérantes, février 2021 | 166 | 56,02 % | 25,61 % | 0,409 | 25,02 % |

Le témoin réassortit exhaustivement les dates de Coinbase à heure UTC et semaine constantes. En strict, une fenêtre isolée est exclue de ce seul témoin ; l’accord aligné sur ses 247 fenêtres est 52,63 %. En tolérant les 279 sont appariables ; **+25,44 points** en alignant le même jour. Le 53 % initial n’est donc pas une simple coïncidence de fréquences sur ces deux semaines, même si près de la moitié des fenêtres restent en désaccord. Exemple de dissymétrie dans la table : 18/41 classes Bitstamp « mèche négative » sont aussi « mèche négative » chez Coinbase, contre 56/99 pour le corps positif. La table complète figure dans les métriques. Les paires réassorties ne sont pas indépendantes et deux semaines ne permettent pas de conclure à un transfert universel. Aucun test de direction.

[Protocole préalable](PROTOCOL.md) · [Code](../../../research/token_grammar/venuechance_h1_901.py) · [Tables et empreintes](metrics.json). Deux répliques octet pour octet ; aucun nouveau téléchargement ni prix ou détail par fenêtre publié. Réserve 2022–26 fermée. Rejouer depuis la racine avec le cache épinglé H1-897 et DuckDB 1.4.3 :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar:/tmp/trame-duckdb-1.4.3" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/venuechance_h1_901.py experiments-local/coinbasetransport897/source /tmp/venuechance.json
```
