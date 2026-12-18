# BTC H+1 — résultat des relations entre blocs de douze minutes

[Protocole](PROTOCOL.md) gelé avant les scores au commit `b925636f007103e52d92afac18b23495aaa9f40b`. 26 277 heures TRAIN 2017–19, 17 520 heures MONITOR 2020–21 ; chaque label MONITOR concorde avec le sens des clôtures relues. Aucun fichier 2022–26.

| Bras | Total | 2020 | 2021 | Réparations / dégradations vs CUT | Borne inf. 95 %, pp vs CUT |
|---|---:|---:|---:|---:|---:|
| CUT | 55,308 % | 56,830 % | 53,807 % | — | — |
| Sac de blocs | 54,970 % | 56,426 % | 53,535 % | 596 / 630 | −0,641 |
| Ordonné | 54,733 % | 56,201 % | 53,288 % | 700 / 774 | −0,931 |
| Ordre inversé | 54,733 % | 56,201 % | 53,288 % | 700 / 774 | −0,931 |
| Permuté par origine | 55,093 % | 56,524 % | 53,682 % | 664 / 676 | −0,564 |

L’ordre réel perd 0,575 point contre CUT et 0,359 point contre la permutation. Aucun bras ne bat CUT sur une année. **Ne pas promouvoir.**

L’inversion globale n’est pas un témoin indépendant pour cette combinaison : elle ne fait que permuter les colonnes de signes et inverser les signes des différences adjacentes. La normalisation colonne par colonne et la pénalité L2 isotrope sont invariantes à cette transformation, donc le modèle a la même capacité. Le score identique ne démontre pas une symétrie du marché. La permutation *par observation*, elle, n’est pas une transformation fixe des colonnes.

## Reproduction

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py ROOT BANK` ; deux exécutions donnent le même JSON octet pour octet. Voir [métriques et hashes d’entrée](metrics.json) et [code](run.py). NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0, scikit-learn 1.8.0. SHA-256 du code exécuté : `34e04da9168d2f9445267d48cb839f480d1e50fcab59fcca3cc0e67ea5b08745` ; métriques : `f61deabb0fda7e41177c6b00134d19dea77e605cbac2e1b6b0b7c2e8dcf828d5`. Aucun prix, poids ou résultat individuel republié.
