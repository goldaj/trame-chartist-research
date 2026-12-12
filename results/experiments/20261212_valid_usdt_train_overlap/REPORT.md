# VALID — Les durées USDt corrigent des jours différents, mais leur accord perd

[Protocole](PROTOCOL.md) 9ff9a82. Rejeu du [pilote gelé](../20261212_d1_usdt_reference_long_train/REPORT.md), 365 jours, 178 non-hausses et 187 hausses. Les deux colonnes donnent non-hausse / hausse réellement observées.

| Décisions face à TWIN | Corrections | Nouvelles erreurs |
|---|---:|---:|
| Long seul | 4 / 0 | 0 / 9 |
| Court seul | 4 / 15 | 28 / 0 |
| Les deux | 1 / 0 | 0 / 3 |
| Union | 9 / 15 | 28 / 12 |

**Unanimité : 55,176 % contre 55,698 % pour TWIN.** Les deux bras ne corrigent en commun qu'un jour et dégradent en commun trois jours. L'union corrige 24 jours et en expose 40 ; ces groupes utilisent la vérité observée, inaccessible à la décision. L'**oracle** rétrospectif qui sait ne garder que les corrections atteint 62,236 %. Pour franchir 60 %, un routeur devrait capter 65,8 % du poids équilibré de ces corrections et ne faire aucun dégât, ou 82,7 % s'il laisse passer 10 % du poids des dégradations. Rien de cela n'a été démontré. Source commune, erreurs différentes mais pas deux preuves indépendantes.

Rejouer `python overlap.py` dans le même dossier que le `check.py` du pilote épinglé à `3dce220`, avec les mêmes caches et gardes, sans changer l'ajustement. Sortie JSON agrégée uniquement. Pas de routeur ajusté, pas de nouveau candidat retenu ; réserve fermée.
