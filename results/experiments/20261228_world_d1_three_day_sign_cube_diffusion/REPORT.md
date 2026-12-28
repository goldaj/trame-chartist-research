# Diffusion du cube des 12 signes multi-actifs

Préenregistrement `d1c649021237c35992eb9722151cd06d1d0720b0`, 504 fixtures de convolution, 64 évaluations, 16 SHA, 346/711 TRAIN et 365/731 DEV. Trois jours de quatre signes, identités conservées, la diffusion mutualise les mots proches sans imposer de factorisation conditionnelle.

| Cible/fenêtre | LAST | COUNT | LOOKUP | DIFF25 | DIFF50 | LOCK25 | LOCK50 | REV-LOCK50 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51.005 | 51.968 | 52.822 | 52.951 | 52.817 | 50.840 | 50.989 | 51.820 |
| ETH 2019 | 56.510 | 53.396 | 51.619 | 54.051 | 56.167 | 55.413 | 57.000 | 55.354 |
| XRP 2019 | 58.100 | 56.689 | 53.069 | 55.995 | 58.673 | 57.210 | 58.710 | 55.995 |
| LTC 2019 | 53.709 | 53.724 | 51.509 | 54.880 | 55.638 | 54.857 | 53.964 | 55.315 |
| BTC 2020 | 57.362 | 59.011 | 53.406 | 54.886 | 54.512 | 54.334 | 54.944 | 55.772 |
| ETH 2020 | 55.271 | 55.506 | 53.132 | 54.277 | 57.164 | 52.425 | 55.008 | 54.248 |
| XRP 2020 | 56.684 | 57.029 | 50.983 | 54.821 | 57.143 | 55.255 | 57.380 | 56.495 |
| LTC 2020 | 53.245 | 51.533 | 51.854 | 51.423 | 52.980 | 50.562 | 52.767 | 52.980 |

2019 189/4096 cellules TRAIN et 152/365 DEV absentes; 2020/21 326/4096 et 218/731 absentes, identiques entre cibles par permutation des identités du cube. BTC récent LOOKUP NLL1,37181, DIFF50 .68703, LOCK50 .68686 (COUNT .68845, LAST .68564). La calibration du dictionnaire rare est améliorée, mais BA53,406/54,512/54,944 vs COUNT59,011, LOCK50 −31 nettes, borne−6,196 pp. REV-LOCK50 55,772 rivalise. ETH 2019 LOCK50 57,000 % vs COUNT53,396, +12 nettes borne+.479 mais en 2020/21 55,008 < COUNT55,506 ; DIFF50 57,164 % récent (+10 nettes borne−.395). XRP et LTC aucun gain transporté. Quatre cibles liées, pas des répétitions indépendantes. Les comparaisons portent uniquement sur même support, pas TWIN apparié. Données Bitstamp préexistantes, pas de nouveau seuil, réserve fermée, code et agrégats seulement. Rejouer `python run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP LTC`; empreintes dans code.