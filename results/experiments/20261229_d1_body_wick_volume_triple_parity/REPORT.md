# J+1 · La parité ternaire corps/mèche/volume échoue malgré un décodeur capable

[Protocole avant test](PROTOCOL.md), version `10b1f20e851358623a40b090eb98cb72001fb080`. FNV du fichier pre-2022 exact, 18 fixtures marges/parité, décodeur effectif validé sur cible artificielle : 8/8 TRIPLE et JOINT ; 4/8 pour chaque bit, parité paire et paire jointe. 116 préfixes, deux replays exacts 10,621/10,847 s. 102 scores dont 12/12 BA LAST/COUNT8 parent exactes, 90 nouveaux ; aucune réserve.

| Fenêtre | LAST | COUNT8 | TRIPLE | TRIPLE-LAG7 | TRIPLE-WICK7 | TRIPLE-BODY7 | JOINT |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44.059 % | 55.274 % | 44.059 % | 48.708 % | 48.774 % | 45.002 % | 46.033 % |
| 2016 | 46.932 % | 54.954 % | 45.302 % | 48.425 % | 50.504 % | 48.013 % | 44.167 % |
| 2017 | 53.403 % | 49.180 % | 44.602 % | 51.697 % | 48.471 % | 48.733 % | 47.672 % |
| 2018 | 55.632 % | 51.347 % | 46.708 % | 47.657 % | 49.312 % | 47.979 % | 46.576 % |
| 2019 | 48.995 % | 50.239 % | 49.444 % | 52.053 % | 50.490 % | 47.985 % | 49.546 % |
| 2020–21 | 57.362 % | 52.992 % | 50.645 % | 49.579 % | 54.107 % | 52.325 % | 51.399 % |

**2020–21 BTC :** TRIPLE 50,645 % contre LAST 57,362 %, 153 réparations/201 dégradations, borne appariée −10,834 points ; COUNT8 52,992 %, borne −5,914. Toutes les quatre catégories TRIPLE observées en TRAIN/test, zéro occurrence inédite ; le problème n'est pas la couverture de code. Les décalages d'une clause changent 298/341/357 codes sur 731 ; TRIPLE-WICK7 atteint 54,107 %, supérieur à TRIPLE mais sans gain robuste vs LAST. JOINT 51,399 %, pas de récupération par capacité supérieure. TRIPLE et WV ne diffèrent que d'une décision récente (et exactement mêmes décisions en 2018), malgré la troisième clause. Leur code n'est pas déclaré mathématiquement identique ; c'est un alias empirique du décodeur sur ces fenêtres.

**2019 BTC :** TRIPLE 49,444 % contre LAST 48,995 % (92R90D, borne −5,511) ; JOINT-LAG7 53,734 %, borne +0,250 contre LAST mais −1,539 contre COUNT8, 51,420 % récemment. Trois des 90 nouvelles comparaisons ont une borne positive contre LAST, aucune simultanément contre COUNT8 ; ce sont les témoins décalés. Aucun transport. Le contrôle positif démontre la capacité à apprendre une parité construite, pas la présence d'une interaction profitable sur marché. Ne pas retoucher les clauses ni multiplier les parités de ces mêmes bits. [Code](run.js) · [Agrégats](metrics.json).
