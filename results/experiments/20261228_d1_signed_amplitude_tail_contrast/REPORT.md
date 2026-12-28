# Contraste signé des queues d'amplitude — J+1

**Verdict : pas de transport.** 48 évaluations, 4096 fixtures (invariance rang, inversion signes, conservation masses), JS 8802 ms. [Protocole](PROTOCOL.md) gelé dans `7061d052facb16666a833240fd8d89e1caa489a4`, [code](run.js), [agrégats](metrics.json). Contraste H−L et 4H−S construits exclusivement des 16 retours passés.

| DEV | LAST | BAG | TAIL-LOW | TAIL-REST | JOINT | ROT | REVERSE | LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44.059 | 46.981 | 48.475 | 48.215 | 50.485 | 47.381 | 51.171 | 53.047 |
| 2016 | 53.068 | 51.712 | 51.364 | 49.634 | 52.665 | 53.718 | 48.278 | 52.060 |
| 2017 | 46.597 | 54.973 | 52.511 | 50.442 | 55.401 | 51.608 | 55.770 | 53.618 |
| 2018 | 44.368 | 45.639 | 55.331 | 51.816 | 51.084 | 45.217 | 49.787 | 52.175 |
| 2019 | 51.005 | 55.065 | 52.867 | 52.855 | 53.898 | 54.529 | 49.892 | 53.280 |
| 2020–21 | 57.362 | 50.203 | 51.475 | 53.503 | 50.810 | 50.841 | 50.062 | 47.293 |

BA en %, support commun à chaque ligne. L'orientation LAST 2016 est sensible à l'amorce ; ce n'est pas un gain par rapport à la cohorte différente amorcée à 33.

- 2018 TAIL-LOW 55,331 % vs44,368 %, +40 correctes nettes, borne +5,002 pp. 2020/21 51,475 % vs57,362 %, −41 correctes nettes, borne −10,401 pp. TAIL-REST meilleur des variantes non témoins récentes 53,503 %, −11 correctes nettes, borne −6,533 pp.
- JOINT 2017 55,401 %, mais BAG54,973 et REVERSE55,770; l'appariement véritable n'est pas isolé. Sur 731 jours récents JOINT50,810 %, ROT50,841, REVERSE50,062, LAG47,293. Les trois contrôles modifient le symbole respectivement 537,534,149 fois.
- L'association des signes et des rangs contient des distinctions réelles, sans signal stable ici. Pas de preuve indépendante, TWIN non apparié, aucune promotion, réserve fermée.
