# D1 · Zigzag externe, friction interne croissante

Sur **1 826 jours**, la nouvelle frontière ferme **315 jours** à J+1. La tête complète donne **54,275 %**, sous TWIN (**54,521 %**), avec 20 réparations et 24 dégradations. L’IC 95 % par mois du delta va de **−0,884 à +0,403 point**. Elle ne bat pas non plus la tête durée seule aux mêmes frontières (54,292 %).

| Bras | TRAIN (fermetures) | MONITOR (fermetures) | Précision équilibrée | Brier |
|---|---:|---:|---:|---:|
| TWIN | — | — | 54,521 % | 0,247736 |
| Zigzag, friction croissante | 217 | 315 | 54,275 % | 0,247484 |
| Mêmes frontières, durée seule | 217 | 315 | 54,292 % | 0,247727 |
| Rotation relative du contenu, jour déjà clos | 219 | 296 | 54,690 % | 0,247606 |
| Zigzag, TRAIN court | 106 | 315 | 54,114 % | 0,247442 |

Le vrai découpage n'a pas d'avantage établi. La rotation n'a pas exactement les mêmes fermetures et son gain nominal contre TWIN ne constitue pas un signal établi : le contraste principal de contenu reste celui à frontières identiques. Le léger mieux en Brier descriptif ne se traduit pas en bonnes directions supplémentaires. La friction ne modélise ni coût ni cause de marché : elle mesure le trajet des clôtures horaires, pas l’ordre intrabougie.

Figures synthétiques : le même zigzag avec friction inverse ne ferme pas ; suffixe modifié et changement d'unité n'altèrent pas une fermeture déjà acquise. Contrôle UTC, deux sorties identiques, aucun prix ou résultat individuel. Réserve 2022–26 fermée. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Agrégats](metrics.json). Depuis le checkout des entrées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD:$PWD/deps:$PWD/research/token_grammar python <chemin-vers-replay.py>`.
