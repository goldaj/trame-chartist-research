# J+1 : le double front ordinal ne bat pas TWIN

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](METRICS.json). **1 785 jours d’apprentissage**, **1 826 jours de comparaison**. Étiquettes sur les vraies clôtures UTC et référence reconstruite (14 champs et ridge d’origine). Les deux moitiés du jour déjà clos sont encodées séparément.

| Bras | Précision équilibrée | Corrections / nouvelles erreurs | Brier |
|---|---:|---:|---:|
| TWIN | **54,521 %** | — | 0,247736 |
| Deux fronts à indices disjoints | 53,843 % | 50 / 60 | 0,247925 |
| Indices partagés autorisés | 53,987 % | 38 / 46 | 0,247731 |
| Ordre intérieur permuté | 54,817 % | 34 / 30 | 0,247719 |
| Âges tirés sur TRAIN | 53,580 % | 31 / 49 | 0,247847 |

La règle disjointe perd **0,678 point** contre TWIN (IC apparié mensuel 95 % **−1,779 à +0,395**). Le léger mieux brut du témoin permuté ne tient pas non plus dans l’intervalle : **−0,595 à +1,167 point**. L’ordre ne fournit pas de gain établi ici. En outre, le témoin d’âge n’est pas transportable tel quel : le candidat a **+12,10 et +8,98 points** de présence contre le tirage appris sur l’ancien historique et les TV valent **0,1544 et 0,1084**. Il échoue aux deux critères fixés. Ne pas promouvoir ni retoucher sur ce lot.

Copier le [précontrôle ordinal](../20261212_d1_ordinal_double_front/check.py) près du script comme `parent.py`, et les définitions du [rejeu TWIN](../20261212_valid_twin_reference_replay/check.py) comme `twin_input.py`. Depuis le cache, `PYTHONPATH=. OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python chemin/check.py`. Tests minuit UTC et de préfixe réussis. Aucun prix, cas individuel ni réserve ouverte. Ce test n’altère pas le candidat multi-actifs gelé.
