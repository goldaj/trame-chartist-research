# H1-812 GOLDBETA · Retirer seulement la composante liée à l’or
 
En lisant BTC en once PAXG, on soustrait tout le rendement de l’or. Ici le modèle ne retire que la composante mesurée sur les données antérieures. Le coefficient appris reste positif et compris entre **0,292 et 0,555** au fil des 14 ajustements mensuels ; avec l’or décalé de sept jours, entre **−0,020 et +0,056**. Le changement de lecture inverse ou neutralise le dernier signe dans **411 des 10 041 heures (4,09 %)**, mais ne rend pas le prochain signe plus prévisible que CUT.
 
| Lecture | Exactitude équilibrée sur mêmes 10 041 h | Brier | Corrections / dégradations |
|---|---:|---:|---:|
| CUT | 54,276 % | 0,247678 | — |
| Composante estimée | 54,237 % | 0,247550 | 174 / 177 |
| Once PAXG, coefficient fixe 1 | 54,187 % | 0,247596 | 155 / 163 |
| BTC/USDT | 54,108 % | 0,247525 | 184 / 200 |
| Or décalé de sept jours | 54,158 % | 0,247524 | 187 / 198 |
| Or séparé | 54,118 % | 0,247584 | 192 / 207 |
 
L’écart estimé–USDT est de **+0,130 point**, IC95 % par mois **−0,020 à +0,286** ; le Brier n’est pas meilleur que celui du témoin USD. Les paramètres du coefficient sont fixés avant mesure et son apprentissage n’utilise aucun signe du futur. Ce sont des comparaisons de représentations, pas des ratios de couverture ou des instructions de trading. Même cible BTC/USD, pas de PAXG avant son existence, sources et horloges [H1-803](../20261209_s3r_exotic_goldnumeraire/REPORT.md). Deux sorties métriques et deux archives privées identiques octet pour octet ; aucun prix ou résultat individuel republié. Réserve fermée ; aucun ordre.
 
[Protocole](PROTOCOL.md) · [Métriques et provenance](metrics.json) · [Code](../../../research/token_grammar/goldbeta_h1_812.py) : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/goldbeta_h1_812.py beta812/a`.
