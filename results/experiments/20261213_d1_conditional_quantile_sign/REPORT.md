# Quantile du rendement : mieux équilibrer les classes ne suffit pas

Même cible BTC/USD Bitstamp, mêmes **1 826 jours** 2017–21 et 14 entrées que TWIN. À la place d'une estimation de probabilité de hausse, le candidat apprend un quantile du rendement et annonce « hausse » s’il est positif. Avec une distribution continue et un quantile correctement estimé, le quantile 1−π sélectionne les cas dont la probabilité de hausse est au-dessus de π ; ici π est estimé sur TRAIN, la perte est lissée et le modèle reste linéaire régularisé.

| Bras | Précision équilibrée | Rappel hausse / non-hausse | Réparées / ajoutées vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 50,56 / 58,48 % | — |
| Quantile médian | 50,008 % | 98,47 / 1,54 % | 471 / 480 |
| Quantile équilibré (1−π) | 52,143 % | 62,05 / 42,23 % | 123 / 147 |
| Quantile équilibré, amplitudes tournées en TRAIN | 52,877 % | 52,49 / 53,26 % | 64 / 89 |

La médiane seule annonce presque toujours une hausse. Le quantile équilibré corrige une partie de ce biais, mais reste **−2,378 points** sous TWIN (IC apparié [−4,146 ; −0,638]) et **−0,735 point** sous le témoin d'amplitudes tournées (IC [−2,139 ; +0,709]). Pas de preuve que les amplitudes réelles donnent ici un signal de direction supplémentaire. Aucun score Brier : ces valeurs ne sont pas des probabilités. Les négatifs ne réfutent pas tous les modèles de quantile, et aucun seuil, niveau de lissage ou régularisation n'a été retouché sur les sorties.

[Protocole avant analyse](./PROTOCOL.md), [script](./check.py), [résultats et SHA](./metrics.json). Contrôle UTC, gradient numérique, références et objectifs vérifiés ; gradient final au plus 1,33×10⁻⁸, 14 itérations au maximum. `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1 python results/experiments/20261213_d1_conditional_quantile_sign/check.py` depuis la racine pré-2022. Aucun accès à la réserve ni publication par date.
