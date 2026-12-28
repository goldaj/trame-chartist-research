# Rang de clôture pondéré volume — H+1

**Verdict : 6 bras enrichis reproduisent intégralement LAST.** 16 évaluations, 4096 fixtures, 16 SHA natifs, 8742 TRAIN. [Protocole](PROTOCOL.md) gelé dans `e4a2df9cb37e4f8b9c7e7105d69fce8119e93a86`, [code](run.py), [agrégats](metrics.json). Proxy volume sur clôture, pas VWAP ni volume par prix.

| DEV | N | LAST BA % | VOLUME BA % | ROT BA % | ROT Δ brut pp | borne pp | rang volume ≠ compte / ROT / REVERSE / LAG |
|---|---:|---:|---:|---:|---:|---:|---|
| 2019AugSep | 1446 | 54.976 | 54.976 | 55.175 | 0.553 | -0.995 | 286 / 465 / 358 / 179 |
| 2019NovDec | 1446 | 56.922 | 56.922 | 57.360 | 0.553 | -0.654 | 329 / 463 / 427 / 228 |

COUNT-RANK, VOLUME-RANK, JOINT, REVERSE, LAG et DIFF produisent exactement les mêmes directions que LAST sur les 2892 origines malgré 615 rangs pondérés différents du comptage simple. ROT (association volume/clôture perturbée) seul change des directions, 148/150, +8 correctes nettes dans chaque fenêtre, bornes négatives. Aucun effet attribuable à l'appariement véritable. Les probabilités peuvent changer sans les décisions, voir NLL. Les supports diffèrent des autres témoins H1 à amorce 33h, ne pas comparer sans appariement. Pas de preuve indépendante, CUT non apparié, réserve fermée, aucune promotion.
