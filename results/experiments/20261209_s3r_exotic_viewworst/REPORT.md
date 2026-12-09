# H1-807 VIEWWORST · Apprendre sur la lecture la moins juste
 
Le modèle pénalise la pire des deux lectures d’une **même heure**, au lieu de choisir la place ou de compter l’heure deux fois. Il réduit l’écart moyen de prévision entre les deux lectures de **65,5 %** face à l’augmentation moyenne sur Bitstamp/Binance, et de **81,2 %** quand les deux lectures sont le même BTC en USDT et en PAXG. Le pire Brier par heure s’améliore face à l’augmentation moyenne, **mais reste moins bon que CUT**, qui ne change pas avec la deuxième lecture.
 
| Paire sur support commun | CUT | Perte de la pire lecture | Augmentation moyenne | Pénalité λ4 | Première vue seule |
|---|---:|---:|---:|---:|---:|
| Bitstamp/Binance, 36 612 h | 56,144 % | 56,069 % | 56,058 % | 56,059 % | 56,088 % |
| Binance USDT/PAXG, 10 041 h | 54,276 % | 54,320 % | 54,169 % | 54,139 % | 54,098 % |
 
L’écart contre CUT sur la cohorte or est de **+0,045 point**, IC95 % par mois **−0,135 à +0,243** (39 corrections, 34 dégradations). La variante n’est pas un gain établi et ne change pas la cible BTC/USD. Son Brier première vue 0,247635 est moins bon que celui de l’augmentation moyenne 0,247531. Sur l’intersection des places, le modèle change 539 décisions (256 corrections, 283 dégradations) et reste sous CUT. La robustesse au changement d’unité ou de place n’est donc pas une preuve de prévision améliorée.
 
Forme des tokens reprise de H1-803 (rangs et efficacités de clôture), contrôle de régularisation H1-801 sur cette forme. Données et origines antérieures à 2022 seulement, pas d’or avant listing, repli CUT hors support, température fixe. Gradient vérifié par différences finies, convergence en ≤27 itérations, deux sorties métriques et deux archives privées identiques octet pour octet. Aucun prix source ou résultat individuel republié. Réserve fermée, aucun ordre.
 
[Protocole](PROTOCOL.md) · [Métriques et provenance](metrics.json) · [Code](../../../research/token_grammar/viewworst_h1_807.py) : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/viewworst_h1_807.py view807/a`.
