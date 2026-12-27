# Annulation ordonnée des impulsions — J+1

Préenregistrement [`c2946c727a1660fa6b0150ac0953cd36319e4552`](https://github.com/goldaj/trame-chartist-research/commit/c2946c727a1660fa6b0150ac0953cd36319e4552). 48 ajustements (8 bras × 6 fenêtres), 15 625 mots synthétiques PASS ; deux exécutions identiques. Réserve fermée. Les masses sont des variations log-prix sur huit clôtures, non des positions financières. Données Bitstamp D1 bornées 2012–2021, empreinte et provenance au protocole ; seuls agrégats et code originaux publiés.

| TEST | TRAIN | N | LAST | NET | CANCEL | LIFO | FIFO | ORDRE INVERSE | NET-LIFO | NET-FIFO |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 721 | 365 | 44.059 | 48.530 | 53.300 | 46.733 | 50.986 | 49.509 | 49.775 | 50.923 |
| 2016 | 1086 | 366 | 53.068 | 49.780 | 49.286 | 48.984 | 51.035 | 49.615 | 49.982 | 51.108 |
| 2017 | 1452 | 365 | 46.597 | 50.548 | 53.065 | 53.852 | 52.606 | 47.908 | 50.503 | 50.792 |
| 2018 | 1817 | 365 | 44.368 | 48.338 | 48.042 | 45.038 | 44.933 | 50.560 | 49.070 | 48.850 |
| 2019 | 2182 | 365 | 51.005 | 50.296 | 53.396 | 49.880 | 53.865 | 57.573 | 51.820 | 50.158 |
| 2020–21 | 2547 | 731 | 57.362 | 53.200 | 51.077 | 52.026 | 50.097 | 49.440 | 49.931 | 49.423 |

BA en %. Borne appariée descriptive, bootstrap par blocs 30 jours.

| TEST | Âges LIFO/FIFO différents | LIFO/inverse différents | LIFO − LAST (borne pp) | LIFO − FIFO (borne pp) | LIFO − inverse (borne pp) |
|---|---:|---:|---:|---:|---:|
| 2015 | 47 | 208 | 0.226 | -6.690 | -8.206 |
| 2016 | 54 | 206 | -8.070 | -3.951 | -4.558 |
| 2017 | 44 | 162 | 2.747 | -0.711 | 1.497 |
| 2018 | 57 | 195 | -3.030 | -2.453 | -10.608 |
| 2019 | 47 | 215 | -7.389 | -7.391 | -13.731 |
| 2020 | 126 | 396 | -8.522 | -1.245 | -0.626 |

Le contrôle FIFO change réellement le découpage (126/731 en 2020/21), et le renversement 396/731. LIFO améliore LAST en 2017 (53,852 % contre 46,597 %, borne +2,747 pp), mais ne bat pas FIFO avec borne positive (−0,711 pp). CANCEL dépasse LAST en 2015 et 2017 avec bornes positives, mais le témoin est faible et l'effet s'inverse sur d'autres périodes. Sur 2020/21, aucun bras ne dépasse LAST 57,362 %, LIFO 52,026 %, FIFO 50,097 %, ordre inverse 49,440 %. Aucun gain directionnel transportable établi. La conservation du net ne prouve pas une mémoire utile. Les transformations ne sont pas un test de suffisance statistique; aucune sélection ni retouche sur ces résultats.

Reproduction : `node runner.js <CSV borné exact>`. Les fichiers épinglés ne contiennent ni données privées nouvelles, ni poids ajustés, ni prévisions individuelles. TWIN 56,317 % descriptif seulement, vecteurs indisponibles. L'objectif 60 % confirmé reste non atteint.
