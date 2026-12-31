# H+1 — Le routeur pondéré J+1 manque de désaccords à l'horizon horaire

[Protocole avant calcul](PROTOCOL.md), commit `fabbb9b3fecb391c6f5bf5b281199692acf37073` · [Code](check.py) · [Agrégats](metrics.json).

16 évaluations dont 4/4 témoins reproduits, 12 nouveaux scores de routeur (9 alias de LAST), 16 SHA, 364 contrôles de préfixe et 16 troncatures/mutations. Deux exécutions CPU à un fil, 0,997/0,928 s, fichiers identiques SHA-256 `f35ffb961bbbe2ddfb2f2c80ec118d2de732fbac15641202d3d40d81aa979bc3`. Paramètres J+1 identiques.

| Fenêtre | LAST | COUNT8 | CAL-PICK | SIDE32 | GLOBAL32 | SHRINK32 | BOUND32 | BOUND32-LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 54,954 | 55,268 | 54,954 | 55,111 | 55,111 | 55,111 | 54,954 | 54,954 |
| 2019NovDec | 57,019 | 57,022 | 57,019 | 57,019 | 57,019 | 57,019 | 57,019 | 57,019 |

**0/12** bornes positives face à LAST et COUNT8. CAL ne contient que six désaccords, tous du même côté prédit. Dans le premier test, COUNT8 diffère quatre fois de LAST, toutes corrections ; SIDE/GLOBAL/SHRINK en retiennent deux sans dégâts, mais sous le témoin COUNT8 (borne −0,326 pp). BOUND et son retard n'agissent pas. Dans le récent, COUNT8 ne diffère que deux fois (1R/1D) ; tous les routeurs reproduisent exactement LAST 57,019 %. Aucune atteinte 60.

Ce test n'invalide pas universellement le principe d'une porte horaire, mais le menu de deux experts pratiquement identiques ne dispose pas d'une couverture suffisante à ce budget. L'absence de dégâts ne constitue pas un gain. L'hypothèse de réponse plus fréquente ne suffit pas lorsqu'il n'y a pas de désaccord ; vérifier la diversité à information et support égaux avant d'entraîner de nouveaux routeurs. Aucun retuning, pas de réserve ni promotion.

Rejeu : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py ROOT_2018H1 ROOT_2018Q3 ROOT_2018Q4 ROOT_2019`. Les fichiers sont vérifiés par empreinte. Seuls agrégats publiés.
