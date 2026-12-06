# H1-XV02 · Binance BTC/USDT : l'avantage de fin de bougie se transfère partiellement
  
[Protocole avant collecte](https://github.com/goldaj/trame-chartist-research/blob/6823456b25b9bf7cd49c4f5bfd24ffd9b9f144b8/research/s3r_exotic/PROTOCOL_XV02_BINANCE_FULL.md) · [Code](../../../research/s3r_exotic/binance_full.py) · [Empreintes et mesures](metrics.json) · [Inventaire](../../../research/data/BTC_VENUE_INVENTORY_20261206.md).

L'historique [Binance public Spot BTC/USDT](https://github.com/binance/binance-public-data) a été récupéré pour les **53 mois d'août 2017 à décembre 2021**, 2,6 Mo compressés avec preuves. Tous les checksums mensuels passent, y compris le checksum de mars 2020 déjà consigné dans TRAME. Les contrôles d'horloge ont écarté 11 bougies raccourcies et 45 lignes non conformes à l'intervalle horaire ou au mois (principalement février 2018), sans les recaler ni les interpoler. Aucune collision résiduelle. **38 166** clôtures horaires valides, **38 110** labels appariés parmi 38 322 origines Bitstamp couvertes par les bornes, **99,45 % de couverture** ; signe identique **92,21 %** du temps.

| Labels natifs, mêmes instants | CUT (%) | Censuré 5 min (%) | Écart plein−censuré (points) | IC 95 % apparié (points) |
|---|---:|---:|---:|---:|
| Bitstamp BTC/USD | 56,11 | 54,61 | +1,50 | [+0,99 ; +1,99] |
| Binance Spot BTC/USDT | 55,23 | 54,55 | +0,68 | [+0,18 ; +1,22] |

Le différentiel est **0,82 point plus faible** sur Binance (Binance − Bitstamp [−1,17 ; −0,48] point). La dernière partie de la bougie Bitstamp contient une information qui se transfère partiellement à ce marché, à prévisions inchangées. Ce test n'isole ni un effet de place, ni un effet USD/USDT, et ne constitue pas un test hors période : les deux marchés ont les mêmes dates. Il ne modifie pas le score canonique H1 ni l'objectif de 60 %.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.binance_full --private crossvenue02 --out crossvenue02/analysis --fetch` ; retirer `--fetch` pour analyser les archives privées originales (empreintes agrégées), nécessite les prévisions gelées CUT-54/CENSOR-115. Python 3.12.16/NumPy 2.3.5, CPU. Deux analyses identiques octet pour octet après récupération. Archives brutes et données par date non publiées, aucune réserve / aucun ordre.
