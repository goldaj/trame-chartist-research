# Transport H+1 de la clôture contre plages relatives des pairs

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/22776768afaa9f82879c78f4a7beca337addd684/results/experiments/20261228_h1_world_cross_range_settlement/PROTOCOL.md). 30 évaluations, 1 000 configurations synthétiques ×3 cibles, 12 SHA Bitstamp natifs. BTC/LTC/ETH USD, deux fenêtres communes 1 458 TRAIN (août–septembre 2019) et 1 458 DEV (novembre–décembre). Plages et clôtures entièrement observées à l'origine. Pas de simultanéité supposée, pas de ré-étiquetage.

| Bras | BTC | LTC | ETH |
|---|---:|---:|---:|
| LAST | 57,207 | 53,661 | 55,429 |
| COUNT | 55,858 | 53,661 | 54,812 |
| RANK | 53,356 | 54,487 | 54,812 |
| OUT | 55,142 | 53,884 | 55,023 |
| INSIDE | 56,142 | 53,913 | 55,023 |
| INV | 55,286 | 52,336 | 55,218 |
| INVINSIDE | 53,961 | 52,712 | 55,079 |
| BOTH | 53,815 | 53,829 | 54,936 |
| OUT-LAG | 56,092 | 52,005 | 55,384 |
| BODY-OUT | 54,714 | 54,145 | 54,429 |

BA en %.

- Le quasi-alias D1 est moins strict à H1. Sur 2 916 origines TRAIN/DEV par cible, |OUT|=2−INSIDE échoue 21 BTC, 1 LTC, 9 ETH fois ; 8/18, 6/18, 7/18 groupes COUNT×INSIDE ont plusieurs OUT. Les décisions OUT et INSIDE diffèrent sur 83,18,0 origines DEV respectivement. Ce résultat distingue information, occupation et décision.
- BTC INSIDE56,142 vsCOUNT55,858 +3 correctes nettes, borne −0,807. OUT55,142 −12 nettes. LAST57,207 (+19 nettes vs COUNT, borne+0,458) demeure supérieur. INV et BOTH ne font pas mieux non plus.
- LTC BODY-OUT54,145 vs COUNT53,661 +7 correctes nettes, borne−1,073 ; ETH INV55,218 vsCOUNT54,812 +6 correctes nettes, borne−0,289. Témoin ETH OUT-LAG55,384 +8 nettes, borne−0,482. Aucun gain transporté et attribué.
- L'identité mathématique en présence d'une intersection commune reste vraie (assertions dans le calcul) : la différence vient de l'enveloppe observée, non d'une autre définition. Ne pas traiter les 31 exceptions comme preuve d'un signal.

CUT gelé descriptif. Reproduction `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python evaluate.py <BTC2019> <LTC2019> <ETH2019>`. Agrégats uniquement. Aucun 60% confirmé, réserve fermée.
