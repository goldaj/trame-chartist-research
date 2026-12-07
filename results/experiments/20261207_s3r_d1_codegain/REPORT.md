# D1-233 CODEGAIN : amplifier le lexique multiplie les bascules, mais dégrade la direction

[Protocole](../../../research/s3r_d1/PROTOCOL_233_CODEGAIN.md) gelé à `614cc8528e972744ac0dbc25229ef200b167aa70` ; mêmes prototypes et prédictions de PHRASEBOOK reproduits bit à bit. Deux encodages supplémentaires avec échelle et moyenne TRAIN seulement, aucun ajustement sur TEST. 1 826 jours Bitstamp 2017–21 ; mêmes plis que TWIN et embargo 20 jours.

| Bras | Direction équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | 0 |
| Distances originales | 54,639 % | 0,247741 | 4 |
| Distances standardisées | 52,402 % | 0,249362 | 393 |
| Prototype le plus proche standardisé | 51,970 % | 0,247690 | 300 |

IC95 % des distances standardisées vs TWIN [−4,177 ; +0,031] points ; zéro année sur cinq gagnée. L'ancien lexique est descriptivement meilleur et le nouveau poids donne une masse de désaccords de 21,44 % sans corrections utiles en net. Plus de décisions modifiées ne suffit pas. L'encodage catégoriel a un Brier légèrement meilleur que TWIN mais sa direction est pire.

`python -m research.s3r_d1.codegain_d1_233 --out daily233` ; deux replays CPU identiques. Fixtures de refit TRAIN, échelle, causalité. Aucun vecteur individuel publié ni réserve ouverte.
