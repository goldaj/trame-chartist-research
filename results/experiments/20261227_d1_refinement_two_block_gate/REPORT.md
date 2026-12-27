# Transport J+1 du préfiltre de raffinement

[Protocole](PROTOCOL.md) épinglé `52b0b02139c71d512230466a6f621d5e69ebd1c2`. 66 bras (36 fits+30 GATE déterministes), deux exécutions identiques, identité de raffinement vérifiée. Support volume positif t−30..t commun ; TEST2015 332 sur365 (33 exclusions), autres 366/365/365/365/731. Les blocs bootstrap 2015 sont en origines retenues, pas jours calendaires contigus ; bornes descriptives. Aucune réserve.

| Fenêtre | LAST % | JOINT FREE % | JOINT GATE % | GATE cellules | Oracle JOINT TEST % | Borne GATE Δ pp |
|---|---:|---:|---:|---:|---:|---:|
| 2015 | 43,242 | 49,691 | 45,162 | 2 | 58,522 | -0,653 |
| 2016 | 46,932 | 47,628 | 46,932 | 0 | 60,604 | 0,000 |
| 2017 | 46,597 | 51,619 | 46,597 | 0 | 59,329 | 0,000 |
| 2018 | 44,368 | 48,375 | 44,368 | 0 | 57,650 | 0,000 |
| 2019 | 51,005 | 47,364 | 51,005 | 0 | 58,817 | 0,000 |
| 2020/21 | 57,362 | 52,606 | 57,362 | 0 | 59,632 | 0,000 |

**29 des 30 GATE** n'admettent aucune cellule, exactement LAST. Seul JOINT2015 active2 cellules,34 bascules (21 réparations/13 dommages), BA45,162 % vs43,242 %, borne−0,653 pp ; FREE49,691 % (borne+2,258) face à LAST particulièrement faible. Aucun transport. En 2020/21, les demi-TRAIN ont des potentiels contradictoires JOINT +3,562 et+1,771 pp, mais zéro cellule durable, global +1,653 pp. Même oracle rétrospectif JOINT ne dépasse pas59,632 % (gain par rapport à oracle coarse+2,270 pp), FREE52,606 % (107/139, borne−7,829), GATE exact LAST57,362 %. En 2016 oracle libre60,604 % mais FREE47,628, GATE46,932 : différence fondamentale entre possibilité rétrospective et détection causale.

MAG/VOL ont potentiel empirique TEST nul en 2020/21 (VOL et les autres variantes peuvent néanmoins modifier les décisions à cause de l'instabilité du fit) ; LOC+0,478 pp oracle, BODY+0,126. Le potentiel empirique sur TRAIN ne garantit pas la persistance du signe de correction, surtout quand l'orientation coarse est faible/instable. Ne pas assouplir la garde après résultat. Privilégier nouvelle information réellement indépendante (ex. demande aux adjudications une fois qualification temporelle faite) et mesurer la contradiction durable plutôt que multiplier les états observés. TWIN gelé non apparié, aucun 60 % confirmé, pas de promotion.

[Code](runner.js) · [Métriques](METRICS.json).