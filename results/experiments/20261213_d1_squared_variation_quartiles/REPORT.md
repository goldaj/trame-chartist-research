# D1 — Le bon ordre des durées ne bat pas le même découpage renversé

Sur **1 826 jours**, les quartiles de variation quadratique donnent quatre longueurs moyennes de **8,42 / 4,51 / 4,28 / 6,79 heures**. Inverser les longueurs déplace une frontière dans 1 807 cas (98,96 %), tout en gardant exactement les mêmes durées dans chaque jour et le trajet toujours dans son ordre réel. Cela ne change que **91 décisions**.

| Bras | Précision équilibrée | Brier | Corrections / dégradations |
|---|---:|---:|---:|
| TWIN | **54,521 %** | **0,247736** | — |
| Marges seules | 53,876 % | 0,247756 | 26 / 39 |
| Quatre blocs fixes | 53,554 % | 0,247763 | 22 / 41 |
| Quartiles aux durées inversées | 54,181 % | 0,247763 | 34 / 42 |
| Vrais quartiles | 54,097 % | 0,247761 | 52 / 61 |

Les vrais quartiles sont nominalement meilleurs que la coupe fixe (+0,542 point), mais pas que leur témoin par jour (−0,085 ; IC mensuel [−1,221 ; +1,111]) ni que TWIN. La différence par rapport au témoin fixe ne permet pas d’attribuer un gain à l’ordre des durées. Aucune retouche.

[Protocole](PROTOCOL.md) · garde UTC, mutation après l'origine, conservation du rendement et multiset contrôlés ; deux replays identiques et TWIN bit à bit. `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1 python run.py` depuis la racine des données après le garde. Aucune sortie individuelle ni réserve.