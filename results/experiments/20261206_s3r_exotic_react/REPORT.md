# Cycle 16 · REACT : états de réaction de la même forme

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/f46d660f065a97368035093e74a3e9d974c3e969/research/s3r_exotic/PROTOCOL_16_REACT.md). BTC/USD Bitstamp H1, mêmes 60 779 entraînement et 17 520 MONITOR. L’ancre compacte a quatre rangs et quatre harmoniques de l’heure UTC (aucune colonne de semaine). Les seuils de régime et les décodeurs sont calculés sur TRAIN uniquement.

| Bras | Direction équilibrée | Brier |
|---|---:|---:|
| Fréquence TRAIN | 50,00 % | 0,249874 |
| Ridge20 | 53,13 % | 0,249231 |
| Ancre 8 | **54,72 %** | 0,247450 |
| Ancre + ratio de volatilité continu | 54,70 % | 0,247444 |
| 2 experts | 54,27 % | 0,247438 |
| 4 experts, primaire | 54,40 % | 0,247440 |
| 4 états additifs | 54,63 % | 0,247457 |
| 4 experts, états TRAIN permutés par mois | 54,74 % | 0,247470 |
| 8 experts | 54,31 % | 0,247502 |

Primaire : −0,33 pp vs ancre (IC apparié mensuel [−0,57 ; −0,08]), −0,23 pp contre additif [−0,47 ; +0,01], −0,34 pp face au placebo [−0,61 ; −0,06]. Un placebo légèrement au-dessus de l’ancre ne constitue un gain pour aucun des deux ; c'est un seul tirage déterministe. Aucun candidat promu. Spécialiser le décodeur par ce ratio ne fait pas mieux que les mêmes champs sans séparation.

Tests : frontières, repli d’état vide, mélange borné et mutation du futur. Deux exécutions identiques octet pour octet. `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.react --out exotic16` sous Python 3.12.16 / NumPy 2.3.5. [Métriques et empreintes](metrics.json), cas bruts hors Git ; aucune cible post-2021 ouverte.

**Suite** : tester une grammaire de forme hors fenêtres usuelles (ondelettes ou aire de position relative en horizons longs), avec un contrôle qui garde la même énergie mais perd la phase. Ne pas ajouter des états de plus au même ratio.
