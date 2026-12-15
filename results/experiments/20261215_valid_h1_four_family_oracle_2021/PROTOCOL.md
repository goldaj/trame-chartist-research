# VALID · Diversité ou volume : quatre familles H+1 sur un même lot

Geler exactement un expert par famille avant d'évaluer : [ordre dette](../20261215_h1_debt_order_same_boundaries/check.py), [fusion pile/file](../20261215_h1_stack_queue_market/check.py), [premier franchissement M1](../20261215_h1_m1_first_crossing_vs_extrema/check.py) et [rotation Nasdaq/S&P](../20261215_h1_nasdaq_sp500_relative/check.py), plus CUT. Hashes locaux :
```
4d145f7326d7d379c332bf59b420756f8acf74f5518dfbbadd57401a1d9c9298  tmp-h1-debt-order/check.py
d28f8ffc45064283f5a58f9d7e67662013624fbd3963cbb996a730606c8b65f6  tmp-h1-stack/check.py
b2dda10c974c4c82719d33b924f2c4e14866d1645efcdf0acd888b7d76786323  tmp-h1-m1-first/check.py
0efe2cb7f39cc3572b76c392ba3c3a21037b2498522180357cf3d3c702d1ec74  tmp-h1-nasdaq-sp/check.py
```
Rejouer les ajustements figés propres à chaque famille sans nouvelle optimisation. Origines 2021 uniquement et cible avant 2022, mêmes 8 759 dates, classe et seuil CUT par origine, même repli. Mesurer réparations exclusives et partagées, pire/ meilleur cas par famille, union et plafond d’un oracle qui change à chaque prévision. Contraintes exploratoires de budget 180, 350, 525 changements et budget libre. Témoin de conception : prendre le menu de 4 contrôles, versions triées des deux parseurs, extrêmes pour M1 et écart relatif retardé pour les indices, même nombre; 512 témoins de placement déplaçant ensemble les quatre masques de renversement réel dans des strates semaine UTC × direction CUT, sans utiliser la vraie classe. Rapporter séparément les scores réellement émis et les plafonds avec labels. Réserve fermée ; pas de diffusion de prix ou décisions à l'heure.
