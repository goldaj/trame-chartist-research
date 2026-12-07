# H1-284 — BLOCKBEAT : les rythmes du réseau ne battent pas CUT

Deux projections de six variations journalières des blocs, transactions par bloc et frais BTC par transaction. Seules les séries terminées au plus tard deux jours avant le dernier minuit sont jointes. Cette marge de délai est une convention de recherche, pas une preuve des millésimes d'origine.

| Variante | Exactitude équilibrée | Brier | Changements vs CUT |
|---|---:|---:|---:|
| CUT gelé | 55,7143 % | 0,245642 | — |
| Alternance BLOCKBEAT | 55,6394 % | 0,245668 | 487 |
| Battements groupés | 55,6841 % | 0,245638 | 740 |
| Retard d'une semaine | 55,6191 % | 0,245676 | 423 |

Écart −0,075 point vs CUT, IC95 % apparié [−0,180 ; +0,031], 22/59 mois devant CUT. Le témoin groupé est meilleur sur les deux métriques. Les origines ajustées ne correspondent qu'à **1796 états journaliers**, et pas à autant de mesures réseau que d'heures. Pas de nouveau repère.

43 800 origines 2017–21 ; tests synthétiques du rythme, échelle, cassure, minuit et labels ; deux calculs identiques. Protocole `0597337727225dab4c6a52b7887548827ed58f47`. Code `research/s3r_exotic/blockbeat_h1_284.py` ; `python -m research.s3r_exotic.blockbeat_h1_284 --out exotic284`. [Métriques](metrics.json). Réserves intactes et aucun ordre.
