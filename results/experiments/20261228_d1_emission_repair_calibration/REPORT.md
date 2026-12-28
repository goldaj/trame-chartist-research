# J+1 · calibration des réparations candidates

**Le transfert révèle surtout une instabilité de la référence entraînée sur la première moitié de TRAIN.** [Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/de18c20d94e8c49cfa9e7e21a26e31d037edf486/results/experiments/20261228_d1_emission_repair_calibration/PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). 3 124 fixtures, deux replays JS identiques 38,2 s cumulées. 54 évaluations causales et 12 diagnostics oracles, CSV 2012–21 strictement, réserve fermée.

| DEV | LAST-A | LAST-FULL | TOP1 | EXCLUSIVE | GATE-TYPE | GATE-JOINT | ORACLE-CANDIDATE | ORACLE-E |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 | 44,059 | 44,059 | 43,892 | 41,864 | 47,168 | 58,900 | 47,083 |
| 2016 | 46,932 | 46,932 | 46,932 | 51,832 | 50,485 | 48,095 | 64,093 | 52,042 |
| 2017 | 53,403 | 46,597 | 53,403 | 50,223 | 51,439 | 51,283 | 68,930 | 57,365 |
| 2018 | 44,368 | 44,368 | 44,368 | 51,062 | 47,630 | 45,765 | 63,068 | 48,785 |
| 2019 | 48,995 | 51,005 | 48,995 | 45,803 | 47,817 | 46,304 | 63,038 | 53,947 |
| 2020–21 | 42,638 | 57,362 | 42,638 | 49,168 | 49,367 | 46,450 | 61,486 | 49,606 |

Sur 2020/21, la première moitié TRAIN (1 444 jours) et le TRAIN entier (2 889) donnent des prédictions exactement inverses sur les 731 journées. LAST-A 42,638 %, LAST-FULL 57,362 %, soit +101 réponses nettes pour FULL. Calibrer après la première moitié sur 1 445 jours donne 450 occasions de bascule et autorise 2/2 cellules signe,5/6 masse,5/6 type,6/17 joint et6/15 retard. GATE-TYPE améliore LAST-A de +44 réponses et borne +3,397 pp, mais fait 49,367 % et perd fortement contre LAST-FULL (borne -13,392 pp). GATE-JOINT ne récupère que 20 réponses, retard 14. Même le score oracle-candidat 61,486 % n'a pas de borne d'amélioration positive vs FULL (-1,961 pp). Il connaît les réponses, et ne constitue pas un résultat prédictif.

En 2017, inversement, LAST-A bat FULL et les corrections affaiblissent A. En 2019, les deux références s'inversent encore sur toutes les journées. En 2018, les gains de plusieurs filtres sont dominés par l'inversion simple de LAST-A. Le résultat local 2015 GATE-JOINT avec borne +1,012 pp ne transporte pas. L'effet observé dépend donc largement de l'orientation de départ, et doit toujours être comparé à la référence TRAIN entière, pas seulement au modèle amputé pour la calibration.

Le prochain axe pertinent est de séparer l'erreur d'orientation du modèle simple de la sélection causale des cas réparables. Il ne faut pas sélectionner de nouveau seuil sur ces fenêtres. Aucun 60 % causal, aucune promotion.
