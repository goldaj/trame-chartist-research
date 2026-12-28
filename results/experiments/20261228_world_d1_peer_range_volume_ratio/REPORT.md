# Vote multi-actifs de l'étendue par volume — J+1
Protocole e87b6231894de5f3c7a2f39ff5452a2d362efda3. 4096 fixtures, hashes natifs vérifiés ; 4 cibles, 2 fenêtres, 8 bras, 64 ajustements. TRAIN 355/720, DEV365/731. Chaque ratio ne se compare qu'au passé du même actif, aucune comparaison de volumes en unités différentes ni interprétation d'impact réel.
 
| Actif / début DEV | LAST | COUNT | RANGE | VOLUME | PAIR | RATIO | ALIGN | LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51.005 % | 51.968 % | 54.279 % | 50.691 % | 51.474 % | 53.799 % | 52.601 % | 54.013 % |
| ETH 2019 | 56.510 % | 53.396 % | 51.045 % | 55.638 % | 56.343 % | 51.631 % | 50.044 % | 49.946 % |
| XRP 2019 | 58.100 % | 56.689 % | 55.935 % | 57.760 % | 57.858 % | 58.002 % | 57.602 % | 55.633 % |
| LTC 2019 | 53.709 % | 53.724 % | 52.710 % | 53.551 % | 51.374 % | 50.233 % | 50.090 % | 52.380 % |
| BTC 2020 | 57.362 % | 59.011 % | 52.824 % | 57.488 % | 53.498 % | 54.145 % | 53.284 % | 54.528 % |
| ETH 2020 | 55.271 % | 55.506 % | 54.579 % | 53.653 % | 51.664 % | 55.437 % | 53.129 % | 54.760 % |
| XRP 2020 | 56.684 % | 57.538 % | 55.418 % | 55.392 % | 54.525 % | 55.604 % | 53.547 % | 57.492 % |
| LTC 2020 | 53.245 % | 51.533 % | 52.237 % | 52.352 % | 51.365 % | 52.267 % | 51.946 % | 50.550 % |

**Conclusion.** BTC RATIO53,799 % 2019 contre COUNT51,968 %, borne −3,645 pp, puis 54,145 % 2020/21 vs 59,011 %, −36 prévisions nettes, borne −7,921 pp. VOLUME seul 57,488 % en dernier lot fait mieux que RATIO mais reste en dessous de COUNT. ALIGN53,284 %. Les votes RATIO et LAG divergent sur 523/731 jours BTC, mais le retard 54,528 % est légèrement supérieur. Les autres actifs n'apportent pas de transfert positif ; le meilleur contraste de ratio reste sans borne positive. La transformation et synchronicité des pairs ne fournissent donc pas de gain directionnel robuste dans cette version. Aucun 60 % confirmé, aucun retuning.
 
Agrégats par classe, NLL et support dans metrics.json. TWIN gelé non apparié. Données Bitstamp natives déjà présentes, recherche personnelle non commerciale, aucune donnée brute, décision individuelle, ni poids publiés. Reproduire `python run.py <BTC2018-19> <BTC2020-21> <ETH2018-19> <ETH2020-21> <XRP> <LTC>` avec fichiers YYYY.json et hashes épinglés. Réserve 2022–26 fermée.
