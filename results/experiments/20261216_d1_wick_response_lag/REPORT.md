# J+1 — Le couplage corps/mèche aide surtout les probabilités, sans gain établi

| Direction équilibrée | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | **55,698 %** |
| Correcteur par déplacement signé | **57,765 %** | 51,751 % |
| Marginales de corps et de mèches séparés | 55,079 % | 53,329 % |
| Corps précédent × mèche suivante | 57,488 % | 53,596 % |
| Mèches tournées à mêmes marginales | 54,216 % | 52,192 % |

Le couplage bat les marginales et le témoin tourné en point sur les deux lots, mais échoue contre TWIN en 2021 (−2,101 points, IC [−6,370 ; +2,019]). Écart 2020 contre TWIN +0,836 point [−3,892 ; +5,505]. 44 corrections contre 43 puis 51 dégradations. Signe du couplage non nul sur 363 jours de chaque lot ; rotation change 169 puis 175 états. Les deux alphabets qui incluent une interaction visitent presque autant d’états (38/37 réel et 37/37 tourné).

Le Brier est plus faible que TWIN en point sur les deux années : 0,240609 vs 0,243257 et 0,246973 vs 0,249911. Les intervalles de gain incluent zéro dans les deux cas, donc **piste de calibration**, pas gain établi ni meilleure direction. Les probabilités peuvent s’améliorer sans traverser le bon seuil. Pas de nouveau seuil testé.

Cohortes 366/365, 1 075 jours d’amorce et 180 jours de mémoire. Précontrôle UTC avec trou et bascules d’heure, mutation des futurs labels et fixture avec mêmes marginales. Rejeu CPU un fil : `python check.py parent.py loader.py`, [parent](../20261215_d1_minute_ordinal_displacement_conflict/check.py) `df9c2a3a0cd61f89b92cf905e40bbf066bf4a72b`, chargeur `10c6180e85ec6d893f128f902da9568d4825835b`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée.
