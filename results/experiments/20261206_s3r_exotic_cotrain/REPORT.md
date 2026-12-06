# H1-138 · COTRAIN : deux courbes et un seul poids par heure, sans gain

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/4dd42270bfa5f443bd6b620ff533322adc2c4ede/research/s3r_exotic/PROTOCOL_138_COTRAIN.md) · [Code](../../../research/s3r_exotic/cotrain.py) · [Mesures](metrics.json).

Sur les mêmes 43 800 origines H1 2017–21, ajouter une vue Binance Spot à demi-poids lors de l'apprentissage donne **54,9859 %** de précision équilibrée contre **55,0115 %** avec la même grammaire ORBIT + heure sur Bitstamp seul, soit −0,026 point, IC apparié [−0,083 ; +0,029]. Le témoin à courbe Bitstamp dupliquée et labels natifs donne 54,9826 % ; celui à courbe Binance et label Bitstamp 55,0326 %. Aucun critère corrigé franchi. Le score contextuel de CUT, qui dispose en plus du M1, reste **55,7143 %** ; cette comparaison méthodologique ne l'utilise pas comme témoin d'attribution.

Deux points de vue ne comptent jamais comme deux heures indépendantes : leur poids combiné est un. Les dates, seuils et évaluations Bitstamp sont conservés. Une collision de nom dans la boucle des plis a été corrigée avant lecture de métrique, sans changement du protocole.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.cotrain --private crossvenue02 --out exotic138`. CPU, Python 3.12.16/NumPy 2.3.5, fixtures de reproduction sous duplication, trous et causalité ; deux répétitions identiques octet pour octet. Agrégats uniquement. Réserves intactes et aucune action de trading.
