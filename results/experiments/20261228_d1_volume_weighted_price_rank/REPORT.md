# Rang de clôture pondéré par le volume — J+1

**Verdict : aucun gain transportable.** 48 évaluations (8 bras × 6 fenêtres); 4096 fixtures validées (invariance affine croissante, poids uniformes, poids nuls), JS 8317 ms. [Protocole](PROTOCOL.md) gelé dans `f961f7c45052cc36d1dd5ce2ae3db68b0c06d89e`, [code](run.js), [agrégats](metrics.json). Proxy volume sur clôture, pas VWAP ni volume par niveau.

| DEV | LAST | COUNT-RANK | VOLUME-RANK | JOINT | ROT | REVERSE | LAG | DIFF | Rang pondéré ≠ compteur |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44.059 | 52.334 | 51.584 | 52.051 | 52.415 | 49.059 | 57.668 | 48.263 | 38/365 |
| 2016 | 53.068 | 45.632 | 46.419 | 45.495 | 48.168 | 48.425 | 46.694 | 48.700 | 46/366 |
| 2017 | 46.597 | 50.671 | 49.860 | 51.625 | 49.752 | 51.104 | 50.314 | 52.318 | 26/365 |
| 2018 | 44.368 | 50.478 | 53.317 | 50.746 | 48.386 | 48.675 | 50.541 | 50.928 | 37/365 |
| 2019 | 51.005 | 52.784 | 52.323 | 54.018 | 51.791 | 54.434 | 54.482 | 50.996 | 30/365 |
| 2020–21 | 57.362 | 53.871 | 52.170 | 53.491 | 54.199 | 53.696 | 55.360 | 50.212 | 64/731 |

BA en %, toujours même support au sein d'une ligne. En 2016 le LAST diffère de la cohorte à amorce 33 jours ; les marges d'orientation du TRAIN historique sont faibles. Ne pas comparer ces deux scores comme un gain de grammaire.

- VOLUME-RANK 2018 53,317 % vs LAST 44,368 %, +32 correctes nettes et borne +3,438 pp; contre COUNT-RANK 2.840 pp, borne -2.098 pp. Sur 2020/21 VOLUME-RANK 52,170 % contre COUNT 53,871 % et LAST 57,362 %, −22 correctes nettes vs LAST; borne −9,106 pp. LAG supérieur 55,360 % mais borne −4,633 pp.
- 64/731 rangs pondérés diffèrent des rangs simples; 43/731 de ROT, 94/731 de REVERSE, 213/731 de LAG. La pondération contient de l'information distincte mais ne fournit pas un avantage directionnel robuste; les témoins peuvent gagner sur la pondération réelle. Pas de masse nulle sur ce dernier lot.
- Les périodes sont réutilisées, le bootstrap est descriptif. Aucune promotion, TWIN non apparié, réserve fermée.
