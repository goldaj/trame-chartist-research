# VALID — isoler le volume ne relève pas la direction J+1

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [Décomposition GRAM](../20261213_gram_turnover_area_additive_witness/REPORT.md)

**1 826 jours**, même direction BTC et mêmes seuils que TWIN. La boucle originale se reconstruit comme somme du terme temporel (volume uniforme) et de l'écart de volume à cette moyenne. Dans la comparaison principale, seul le volume change de position ; l'ordre de rendement et les entrées de temps sont identiques.

| Bras | Précision équilibrée | Corrections / dégradations vs TWIN |
|---|---:|---:|
| TWIN | 54,521 % | — |
| Entièrement temporel | 53,580 % | 61 / 79 |
| Temps + résidu de volume réel | 53,614 % | 60 / 77 |
| Temps + résidu de volume tourné | 53,224 % | 59 / 84 |

Le vrai bat nominalement le témoin de volume tourné de **0,390 point**, **26 décisions** diffèrent. Par contre le volume réel n'ajoute que **0,034 point** au témoin temporel seul et reste **0,907 point** sous TWIN. Le Brier réel et temporel est pratiquement identique. Ce contrôle ne montre pas que l'ordre de volume soit inutile sur toute famille, mais il ferme l'interprétation d'un progrès directionnel pour cette boucle. Essai descriptif sans réglage supplémentaire ; ancien calcul et référence reproduits, deux ajustements exacts, réserve fermée.