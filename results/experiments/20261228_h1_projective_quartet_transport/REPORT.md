# Birapport projectif H+1 : contrôle intégral des seuils, pas de signal de magnitude

[Protocole avant fit](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [Gel](https://github.com/goldaj/trame-chartist-research/commit/2cd2290d1a8634398c667afb83cdd2675ebb0ea9)

16 SHA de données et 625 fixtures Python, 75 ordres faibles et 9 codes fins identiques au JS J1. Le quadruplet (1,3,4,7) et ses 24 permutations atteignent exactement les trois codes de frontière absents de la première grille (−1, 1/2, 2), soit **12/12 codes** sur les deux ensembles. Invariance affine, homographique via fractions et retournement vérifiés. Aucun seuil ajusté. 8 755 TRAIN H1 2018, deux DEV 2019 de 1 459 origines, aucun code inédit. 12 évaluations.

| Bras | Août–septembre 2019 | Novembre–décembre 2019 |
|---|---:|---:|
| LAST | 54,818 % | 57,236 % |
| ORDER | 53,708 % | 57,335 % |
| COARSE | 54,681 % | 57,099 % |
| FINE | 54,681 % | 57,099 % |
| FINE-LAG | 54,756 % | 57,238 % |
| ORDER-FINE | 54,128 % | 56,719 % |

FINE et COARSE donnent exactement la même décision sur les deux périodes (0 changement entre eux), 4 et 2 bascules contre LAST, toutes défavorables en net. LAG a 3 et 2 bascules, aucune borne positive face à LAST. ORDER-FINE n'apporte pas de gain, 294/283 bascules et bornes −2,783/−2,232 pp contre LAST. Le signal 2017 J1 de COARSE, alias de l'ordre et non magnitude, ne se retrouve pas sur H1. L'égalité des décisions n'implique pas égalité des probabilités. **Aucun transport**, aucun 60 % confirmé ni réserve ouverte. CUT exact non apparié.
