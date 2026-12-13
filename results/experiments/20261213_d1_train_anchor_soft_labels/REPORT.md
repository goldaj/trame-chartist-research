# D1 : stabiliser les labels de TRAIN ne suffit pas à battre TWIN

[Protocole](PROTOCOL.md) · [Code](check.py). Rejeu : préparer les caches épinglés `input/` et `daily39/`, puis `python research/trame_parallel/valid_midnight_marker.py && python check.py` avec `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1`. Reproduction de la cible UTC, sélection de TEST sur les seules bougies passées, absence d’effet des labels hors TRAIN et repli exact vérifiés.

| Bras sur 1 826 jours (1 706 ajustables) | Précision équilibrée | Brier | Réparées / ajoutées |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Labels durs | 53,478 % | 0,247999 | 82 / 102 |
| Lissage de TRAIN autour de la clôture | 53,749 % | 0,247983 | 89 / 104 |
| Lissage redistribué dans la même classe TRAIN | 53,232 % | 0,248000 | 78 / 103 |

**330 des 1 775 cibles** qui entrent dans au moins un TRAIN reçoivent une valeur différente après lissage (18,59 %). Le plus tardif des trois labels auxiliaires est déjà connu avant l’embargo. Aucune cible de TEST remplacée. Le lissage fait +0,271 point par rapport aux mêmes ratios avec labels durs (IC95 mensuel [−0,591 ; +1,103]), +0,517 contre le témoin redistribué (IC [−0,478 ; +1,469]), mais −0,771 vs TWIN (IC [−2,426 ; +0,719]). Aucun avantage établi pour le signe original ; ne pas choisir d'autre décalage sur ce lot. Ce test n’exclut pas un traitement de bruit avec de nouveaux capteurs. Réserve fermée.
