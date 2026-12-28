# Rotation du classement relatif des actifs — J+1

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/d5f75969598c041454eae03f6419a14b6f6cccb7/results/experiments/20261228_world_d1_cross_section_rank_turnover/PROTOCOL.md). 80 évaluations, 6 561 couples synthétiques × 4 cibles (26 244 contrôles), 16 SHA d'archives natives vérifiées. 330/695 TRAIN, 365/731 DEV, quatre cibles BTC/ETH/XRP/LTC USD. Rendements relatifs exacts, relations ternaires et égalités conservées. Première exécution arrêtée avant toute métrique par un contrôle d'initialisation t=2 : l'ancien rang t=1 n'est pas calculé par l'encodeur de transition. Correction du contrôle à t≥3 avant mesure ; aucune origine admissible (t≥34) changée.

| Bras | BTC 19 | ETH 19 | XRP 19 | LTC 19 | BTC 20–21 | ETH 20–21 | XRP 20–21 | LTC 20–21 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 51,005 | 56,510 | 58,100 | 53,709 | 57,362 | 55,271 | 56,684 | 53,245 |
| COUNT | 51,968 | 53,396 | 56,689 | 54,332 | 59,011 | 55,506 | 57,029 | 51,533 |
| RANK | 50,090 | 51,965 | 53,054 | 50,938 | 56,139 | 50,973 | 55,099 | 52,508 |
| DELTA | 48,197 | 51,239 | 52,066 | 52,898 | 53,581 | 55,464 | 56,135 | 50,729 |
| OWN-CHG | 51,339 | 53,131 | 50,460 | 50,255 | 52,536 | 53,943 | 55,537 | 52,271 |
| PEER-CHG | 48,332 | 48,398 | 55,777 | 49,505 | 52,671 | 54,400 | 53,588 | 52,821 |
| PEER-FLIP | 48,332 | 48,398 | 55,777 | 49,505 | 52,671 | 54,400 | 53,588 | 52,821 |
| PEER-LAG | 49,277 | 53,902 | 58,024 | 56,486 | 51,386 | 50,837 | 53,911 | 54,232 |
| LAG-RANK | 49,345 | 52,797 | 52,783 | 52,748 | 54,711 | 54,054 | 57,202 | 51,571 |
| JOINT | 49,677 | 49,877 | 52,217 | 51,832 | 53,290 | 51,872 | 53,705 | 49,690 |

BA en %.

- BTC 2020/21 : rang modifié sur 543/731 origines, relation propre modifiée sur 598/731, relations entre pairs modifiées sur 603/731 ; PEER-CHG diffère du retard sur 539/731. Les états sont donc effectivement distincts. Pourtant RANK 56,139 % vs COUNT 59,011 %, −17 bonnes décisions nettes, borne −5,454 point. PEER-CHG 52,671 %, −45 nettes, JOINT 53,290 %, −43 nettes.
- LTC PEER-LAG 56,486 % en 2019 et 54,232 % en 2020/21, par rapport à COUNT 54,332 et 51,533 %, +7/+20 nettes, mais bornes −2,158 et −0,091 point. C'est le témoin retardé, non la nouvelle information de turnover. Aucun résultat attribué aux quatre cibles.
- **Quotient de support observé** : diagnostic exact après exécution sur les 1 426 origines communes TRAIN/DEV, zéro égalité entre les quatre rendements aux instants t et t−1. Sans égalité, chaque changement de relation d'une paire est une inversion stricte ; PEER-FLIP = PEER-CHG, exact 0/1426 différences pour chacune des 4 cibles. Les 8 ajustements FLIP sont des replays redondants ici (pas une identité universelle lorsque des égalités sont possibles). Le contrôle est reproductible via audit.py.

Pas de promotion ni 60% confirmé. TWIN gelé descriptif, non apparié. Reproduction `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python evaluate.py <BTC2018-19> <BTC2020-21> <ETH2018-19> <ETH2020-21> <XRP> <LTC>`, puis mêmes arguments audit.py. Agrégats uniquement, réserve fermée.
