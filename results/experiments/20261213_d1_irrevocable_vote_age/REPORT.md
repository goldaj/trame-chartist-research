# D1 : la vitesse du vote ne bat pas le verdict simple

[Protocole avant essai](PROTOCOL.md) · [Code](check.py). Rejeu cloud : préparer `daily39/` et `input/` épinglés dans le code, puis `python research/trame_parallel/valid_midnight_marker.py && python check.py` avec `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1`. Précontrôle UTC, 64 mots synthétiques, mutation des labels de score et repli passés.

| Bras sur 1 826 jours (1 706 ajustables) | Direction équilibrée | Brier | Réparées / ajoutées |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Verdict seul | 54,080 % | 0,247980 | 55 / 64 |
| Verdict et âge réel | 53,749 % | 0,248022 | 57 / 72 |
| Verdict et âge décalé | 53,376 % | 0,247828 | 67 / 88 |

Le verdict ferme avant la sixième tranche sur **1 166 / 1 706 jours**, et le témoin modifie l’âge sur **1 229**. Âge réel : −0,771 pt contre TWIN (IC95 mensuel [−2,115 ; +0,477]), −0,331 pt contre verdict seul [−1,090 ; +0,423], +0,373 pt contre âge retardé [−0,678 ; +1,491]. Le témoin casse l'association date-âge mais ne garantit pas la même distribution âge/verdict. La [propriété structurelle](../20261213_gram_nested_prefix_information/REPORT.md) est exacte ; l'âge n'a pas montré d'effet directionnel additionnel dans le marché. Pas de retuning, réserve fermée.