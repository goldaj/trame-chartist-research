# Centroïde prix-volume · Transport H+1

8 ajustements, 8738 TRAIN 2018 / 2884 TEST 2019, deux blocs contigus 1442 et 1442 h, 16 SHA natifs Bitstamp vérifiés, fixtures invariance et concentration réussies. Rien acquis sur le réseau, réserve fermée, cible USD inchangée. Les ancrages sont des moyennes de clôtures pondérées, pas le vrai VWAP. CUT non apparié, ne pas interpréter le score de ce support comme un dépassement.

| Bras | BA | changements vs LAST | réparations/dégradations | borne Δ vs LAST (pp) | borne Δ vs E-CROSS (pp) |
|---|---:|---:|---:|---:|---:|
| LAST | 56.033 % | 0 | 0/0 | 0.000 | 0.000 |
| E | 56.033 % | 0 | 0/0 | 0.000 | 0.000 |
| W | 56.033 % | 0 | 0/0 | 0.000 | 0.000 |
| REV | 56.033 % | 0 | 0/0 | 0.000 | 0.000 |
| ROT | 56.033 % | 0 | 0/0 | 0.000 | 0.000 |
| BOTH | 56.033 % | 0 | 0/0 | 0.000 | 0.000 |
| W-CROSS | 56.102 % | 2 | 2/0 | 0.000 | 0.034 |
| E-CROSS | 55.965 % | 2 | 0/2 | -0.140 | 0.000 |

- E/W/REV/ROT/BOTH : cinq raffinements produisent exactement LAST 56,033 %. Les symboles W/E diffèrent sur 144/2884, W/REV 206/2884, W/ROT 152/2884. Différence de représentation sans décision différente.
- W-CROSS 56,102 %, deux réparations, aucune dégradation et borne appariée nulle par rapport à LAST, E et REV. E-CROSS 55,965 %, deux dégradations ; W-CROSS gagne +0,137 pp sur E-CROSS (borne +0,034 pp) par quatre changements. Ce contraste n'est pas une amélioration établie sur LAST ni une validation indépendante : effectif de décisions modifiées minuscule et mêmes dates explorées.
- Pas de transport directionnel probant du centroïde propre/monde J+1. Aucun gain confirmé, pas de retune. [Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json).
