# Horloge des extrema H+1 : le placebo reste devant sur LTC
[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 1 450 origines TRAIN et 1 450 DEV appariées, LTC/USD Bitstamp 2019, aucune traversée d'octobre. 729 mots synthétiques vérifient la permutation à contenu constant et les invariants de signe.

| Représentation | Exactitude équilibrée |
|---|---:|
| Quantiles seuls | 51,52 % |
| Quantiles + amplitudes d'excursion | 51,29 % |
| Avec instants réels des extrema | 51,57 % |
| Avec instants calculés après permutation | 51,95 % |

L'horloge réelle change 42 décisions par rapport au contenu seul, avec +0,28 point et borne appariée inférieure −0,65 point. Elle ne bat pas le placebo, ni n'établit un transport. Plus de résolution de forme ne se traduit pas ici en meilleur sens du marché. Le témoin permuté ne devient pas un candidat retenu. Aucun score BTC/CUT, aucune réserve.
Double rejeu identique : `52d21caeab17ff51bc2cef4c2e366f4c519072406be444e47bb521ccc0931f79`. Rejouer `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py LTC_H1_2019` avec quatre sorties JSON Bitstamp dont les hashes sont dans les métriques.