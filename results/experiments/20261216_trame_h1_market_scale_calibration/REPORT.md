# BTC H+1 — Le recalibrage causal du token ordre–amplitude ne bat pas CUT

**55,114 %** pour le meilleur recalibrage causal de cet essai, contre **55,308 %** pour CUT sur **17 520 heures** des mêmes origines 2020–2021. L'interaction ordre×amplitude ajoute des erreurs, et son témoin retardé d'une semaine lui est légèrement supérieur. Le gain de l'expérience synthétique ne se reproduit pas ici.

| Représentation | 2020 | 2021 | Total | Corrections / erreurs ajoutées |
|---|---:|---:|---:|---:|
| CUT figé | 56,830 % | 53,807 % | 55,308 % | 0 / 0 |
| Ordre seul | 56,774 % | 53,453 % | 55,102 % | 120 / 156 |
| Seuil fixe, additif | 56,732 % | 53,325 % | 55,017 % | 110 / 161 |
| Seuil fixe, interaction | 56,814 % | 53,360 % | 55,075 % | 113 / 154 |
| Médiane causale, additif | 56,809 % | 53,441 % | 55,114 % | 117 / 151 |
| Médiane causale, interaction | 56,796 % | 53,429 % | 55,102 % | 118 / 154 |
| Médiane retardée, additif | 56,738 % | 53,464 % | 55,090 % | 119 / 157 |
| Médiane retardée, interaction | 56,762 % | 53,486 % | 55,113 % | 119 / 153 |

## Protocole comparatif

Transfert des [témoins synthétiques](../20261216_trame_causal_scale_calibration/REPORT.md) sur le [panel figé des extrema](../20261216_trame_h1_persistent_extrema/REPORT.md), sans toucher à la réserve. Précontrôle : bornes et empreintes des cinq fichiers minute Bitstamp annuels 2017–2021 et de la référence CUT, ancres identiques à l'expérience extrema précédente. Pour chaque séquence de 61 clôtures minute strictement closes, coder lequel des deux extrêmes arrive avant l'autre, et l'amplitude comme étendue des log-prix. Garder la première occurrence pour les égalités, selon le choix déterministe du code. Première décision possible à l'origine historique de CUT : aucune bougie nouvelle ou cible future utilisée. Une seule série, BTC.

Seuil fixe : médiane des amplitudes éligibles avant 2020. Seuil causal : 64 heures écoulées et au moins 48 observations disponibles, observation actuelle exclue. Témoin : même statistique décalée de 168 h UTC. Sept variantes et CUT sur la même intersection ; **26 061** origines TRAIN et **17 417** éligibles en 2020–2021. Sur les **103** origines MONITOR non éligibles, chaque variante rend exactement la décision CUT, aucun cas supprimé du score. Les modèles régressent le résidu CUT avec ridge standardisé sur TRAIN (0,1), coefficient de mélange 0,25 et même seuil de décision que CUT, paramètres repris de la référence extrema. Aucune sélection de fenêtre ni ouverture d'une autre période à partir des scores. Ici « meilleur » décrit l'ordre des variantes après calcul, pas une promotion.

La causalité de l'échelle est nécessaire, pas suffisante. Ce test n'établit ni l'efficacité de ce token pour la direction, ni l'absence de valeur pour l'amplitude. Le différentiel causal/décalé change de signe selon la forme du modèle et ne justifie pas une recherche de seuil sur le même MONITOR. Aucune validation indépendante, aucune extrapolation de rentabilité.

Rejouer `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 run.py <racine-des-caches-pre2022>`. Les métriques agrégées se reproduisent octet pour octet (SHA-256 `ffe780ce5d8dbc7c4cb13d1790b660176a5c3772aeffd572b84d57f370bb2c49`). Pas de prix ni de décisions individuelles redistribués.
