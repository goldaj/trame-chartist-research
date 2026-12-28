# Quotient des trajectoires des pairs sur trois jours

Préenregistrement `ffe31aa104b66f4129ec5c23ef7c736b3797eb21`, 4096 mots nominaux exhaustifs et 28672 contrôles d'invariance. Trois trajectoires de trois bits sans identité: multiset de 3 parmi8 (120), ×8 mots propres =960. 64 classes de multiplicité1,448 de3,448 de6. Comptes indépendants par jour 512 états; permutation quotidienne différente préserve ces comptes, mais peut changer le multiset de trajectoires. 64 évaluations historiques et 16 SHA, mêmes cas.

| Cible/fenêtre | LAST | COUNT | ORDERED | TRAJ-EQ | TRAJ-ORBIT | DAY-EQ | DAY-ORBIT | TRAJ-ROT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51.005 | 51.968 | 52.822 | 56.626 | 56.626 | 56.377 | 56.377 | 55.513 |
| ETH 2019 | 56.510 | 53.396 | 51.619 | 53.716 | 53.716 | 53.089 | 53.089 | 53.167 |
| XRP 2019 | 58.100 | 56.689 | 53.069 | 55.256 | 55.256 | 55.694 | 55.694 | 55.000 |
| LTC 2019 | 53.709 | 53.724 | 51.509 | 52.027 | 52.027 | 51.456 | 51.456 | 52.282 |
| BTC 2020 | 57.362 | 59.011 | 53.406 | 53.293 | 53.293 | 53.195 | 53.195 | 53.017 |
| ETH 2020 | 55.271 | 55.506 | 53.132 | 52.496 | 52.496 | 53.325 | 53.325 | 52.454 |
| XRP 2020 | 56.684 | 57.029 | 50.983 | 54.044 | 54.044 | 53.976 | 53.976 | 53.511 |
| LTC 2020 | 53.245 | 51.533 | 51.854 | 52.026 | 52.026 | 52.004 | 52.004 | 51.720 |

BTC récent support TRAIN 326→227→212 et absents DEV 218→129→104 (ordonné, trajectoires, comptes). TRAJ-ROT diffère en token sur 95/731. BA ORDERED53,406, TRAJ53,293, DAY53,195, ROT53,017 <COUNT59,011; TRAJ−42 bonnes réponses nettes, borne−9,963. NLL diminue de1,37181 à1,21879/1,20666 mais reste loin de COUNT .68845. 2019 TRAJ-EQ56,626 vsCOUNT51,968 +20 nettes, borne+.203; DAY-EQ56,377 +19 borne+.226, ROT55,513 borne négative. Effet non transporté. Toutes les BA des prior égaux/orbitaux identiques; vérifier les vecteurs dans les agrégats. Les 3 pairs ne sont pas forcément échangeables en réalité : quotient est une hypothèse, pas preuve de symétrie du marché. Cibles corrélées, dates réutilisées, aucun succès indépendant. Pas de nouvelle acquisition, TWIN non apparié, réserve fermée, Bitstamp historique pour recherche non commerciale. Rejouer `python run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP LTC`; empreintes dans code.