# H1-834 · RECENCYTURN

**Pas de gain directionnel établi.** Dans un vocabulaire de quatre mouvements, on arme quand l’ordre des premières apparitions coïncide avec celui des dernières. La première rotation d’un rang clôt ensuite le mot. Le test synthétique distingue une rotation de la répétition du dernier type ; une modification de la suite après fermeture ne modifie pas le token. Le premier mouvement sert à déterminer l’expansion du deuxième.

Sur **43 795 heures appariées en MONITOR 2017–21**, la règle ferme **15 858** fois à la minute (36,21 %, médiane 16 min), contre **1 716** en 5 min (3,92 %, médiane 30 min). Le résultat 5 min reste un autre échantillonnage, pas un témoin à couverture de fermeture égale. TRAIN 2015–16 : 17 416 origines dont 2 722 fermetures M1 ; TRAIN 2013–16 : 34 619 dont 5 291 fermetures M1. Les cinq heures sans fenêtre exacte restent sur CUT dans le résultat intégral.

| Règle | TRAIN court | TRAIN long | Choix changés (long) |
|---|---:|---:|---:|
| CUT apparié | 55,716 % | 55,716 % | 0 |
| Rotation armée M1 | 55,736 % | 55,711 % | 123 |
| Rotation armée 5 min | 55,730 % | 55,728 % | 27 |
| Rotation sans armement M1 | 55,700 % | 55,718 % | 63 |
| Renversement armé M1 | 55,726 % | 55,720 % | 72 |

BA équilibrée. M1 long moins CUT = −0,005 point, IC apparié par mois 95 % [−0,055 ; +0,045] points, borne corrigée à −0,071. Sur toutes les 43 800 origines, **55,709 %** contre **55,714 %**. Plus de fermetures structurées n’apporte pas un score directionnel plus élevé et plus de TRAIN n’aide pas cette grammaire sur ces dates. Brier et contrôles dans [metrics.json](metrics.json). Réserve 2022–26 fermée ; aucun ordre. Or non testé dans cette variante.

[Protocole préalable](PROTOCOL.md), [code](../../../research/token_grammar/recencyturn_h1_834.py). Exécution depuis la racine avec `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/recencyturn_h1_834.py <sortie>`. Deux exécutions : JSON agrégé et archive locale des prédictions identiques à l’octet ; seule la sortie agrégée est publiée.
