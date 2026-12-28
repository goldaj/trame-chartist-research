# J+1 · Suffixe d'intersection des ranges

[Protocole](PROTOCOL.md) gelé 03787cb497ad5307643345bf7610ff79a479a47d. 65 536 fixtures d'intervalles passent, maximalité et réflexion ; 6562 mots sans rupture sur 8. CSV Bitstamp 2012–21 validé, 36 évaluations. Pas de réserve.

| Période | TRAIN | N | LAST | AGE | SIDE | PLACE | FIXED | LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 1087 | 365 | 44.059 % | 47.202 % | 52.835 % | 43.679 % | 48.143 % | 50.771 % |
| 2016 | 1452 | 366 | 53.068 % | 48.617 % | 52.976 % | 50.201 % | 45.247 % | 52.134 % |
| 2017 | 1818 | 365 | 46.597 % | 45.013 % | 52.605 % | 45.614 % | 46.597 % | 53.034 % |
| 2018 | 2183 | 365 | 55.632 % | 50.478 % | 49.592 % | 48.880 % | 50.562 % | 49.039 % |
| 2019 | 2548 | 365 | 51.005 % | 47.979 % | 53.282 % | 49.974 % | 48.948 % | 53.581 % |
| 2020–21 | 2913 | 731 | 57.362 % | 53.161 % | 50.661 % | 53.449 % | 57.362 % | 51.102 % |

**Lecture :** SIDE en 2015 améliore LAST de +8,777 pp (borne +3,251, 115 réparations /82 dommages) et AGE de +5,633 pp (borne +1,357), mais ne dépasse pas nettement LAG (+2,065 pp, borne −1,226). En 2017, +6,008 pp contre LAST (borne +0,061), LAG est supérieur en point. En 2019, +5,303 pp vs AGE (borne +2,267) mais +2,276 pp vs LAST à borne négative. En 2020–21 SIDE 50,661 % vs LAST 57,362 %, 143 réparations /194 dommages, borne −10,389 pp. 643/731 clôtures de suffixe (rupture avant 8). FIXED reproduit les décisions de LAST dans cette fenêtre. Le côté de la rupture porte parfois une information par rapport à la seule durée, mais ne se transporte pas contre LAST et le retard ; aucune promotion. Le contrôle FIXED traite les intersections vides selon le protocole et ne représente pas un véritable intervalle dans ces cas. TWIN 56,317 % sur support gelé non apparié, aucun 60 % confirmé.

[Code](run.js) · [Agrégats](metrics.json)
