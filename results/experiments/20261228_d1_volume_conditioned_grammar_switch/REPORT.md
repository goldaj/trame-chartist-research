# J+1 · grammaire commutée par le vote d'activité

**Le volume modifie effectivement le choix de la prochaine grammaire, sans gain directionnel transportable.** [Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/d0c85604bd97baaa353513bc8906f630ea4c39b7/results/experiments/20261228_d1_volume_conditioned_grammar_switch/PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). 66 bras, 46 656 mots synthétiques, 1 959 552 vérifications d'invariance/préfixes par replay ; 2 094 différences de mode volume/unitaire et 3 820 vs volume renversé. 757 paires de durées décalées exactement. Deux exécutions identiques, 69,1 s cumulées. CSV 2012–21 strictement, réserve fermée.

| DEV | LAST | VOLUME | UNIT | LAGVOL | REVERSE | GEOM | CLOCK-LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 | 48,047 | 49,274 | 50,389 | 50,141 | 51,835 | 51,504 |
| 2016 | 53,068 | 49,789 | 45,971 | 50,192 | 46,694 | 49,918 | 47,436 |
| 2017 | 46,597 | 52,203 | 53,081 | 54,063 | 48,750 | 51,130 | 48,121 |
| 2018 | 44,368 | 52,880 | 51,847 | 52,986 | 49,016 | 50,251 | 48,991 |
| 2019 | 51,005 | 53,916 | 47,135 | 51,770 | 47,118 | 51,220 | 50,243 |
| 2020–21 | 57,362 | 49,146 | 51,818 | 51,138 | 48,562 | 50,988 | 49,076 |

Sur 2020/21, le token VOLUME diffère de UNIT sur 421/731, du retard volume sur 330, de la permutation interne sur 464, du calendrier décalé à durées identiques sur 520. La règle choisit AREA sur 543/731 origines. Mais VOLUME 49,146 % contre LAST 57,362 %, -49 réponses nettes, borne -11,872 pp. Aucun avantage face à UNIT, retard ou calendrier de mêmes durées. Le volume renversé est un témoin calculé seulement à la fermeture du mot, pas un volume futur.

2019 : gain local vs UNIT (borne +1,303 pp) mais négative vs LAST et retard, donc pas de gain attribué au calage. En 2018, VOLUME 52,880 % vs LAST 44,368 %, mais inverse LAST 55,632 %, FIX4 et LAGVOL font mieux ; effet du signe de référence instable. Ne pas modifier le vote ou seuils suite à ce lot. La règle est causale et différente mais ne crée pas une information exploitable. Aucun 60 % confirmé.
