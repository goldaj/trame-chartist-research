# Attribution locale de la commutation volume

**La divergence récursive de tokens surestime le nombre de nouveaux choix indépendants.** [Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/a6c49729bc04969d57f30b5bec7194e6044d974c/research/glass_ceiling/20261228_d1_volume_switch_local_attribution/PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). 6 561 mots synthétiques de huit signes, 52 488 configurations de votes sur préfixe, deux exécutions identiques. Les deux modes peuvent fermer à des longueurs différentes sur 4644/6561 mots (synthétiques). Corpus antérieur à 2022 seulement, 756 fermetures avec huit barres suivantes disponibles, 535 dans les six fenêtres DEV. Aucun fit ni prédiction nouvelle.

| Lot | Fermetures | Modes MED/AREA à durée suivante différente | UNIT : mode différent / durée différente | Retard volume | Volume renversé | GEOM |
|---|---:|---:|---:|---:|---:|---:|
| 2015 | 72 | 56 | 12/11 | 13/10 | 15/13 | 50/39 |
| 2016 | 81 | 69 | 16/13 | 15/11 | 18/14 | 60/51 |
| 2017 | 76 | 56 | 10/7 | 9/6 | 15/11 | 52/39 |
| 2018 | 75 | 59 | 17/13 | 13/10 | 18/12 | 59/47 |
| 2019 | 78 | 58 | 12/9 | 13/11 | 11/9 | 56/43 |
| 2020–21 | 153 | 124 | 32/25 | 30/19 | 42/32 | 122/99 |

En 2020/21, le flux VOLUME présente 153 décisions de choix de mode sur mots clos. À frontière identique, la règle de volume diverge de UNIT 32 fois (20,92 %), dont 25 entraînent une fermeture différente sur la suite effectivement réalisée ; 7 divergences ne déplacent pas la frontière. Le précédent replay récursif comparait 421/731 tokens à UNIT, pas 421 choix de mode indépendants. La longueur suivante est rétrospective, utilisée uniquement pour ce diagnostic. Ne pas l'utiliser comme information à l'origine. Cela ne prouve aucun effet prédictif ; le lot causal a déjà montré un résultat négatif.

Contrôle utile pour les futures commutations : comparer les décisions de la politique sur un préfixe effectivement identique avant d'attribuer les divergences accumulées à la nouvelle information. Une variation de parseur en cascade ne constitue pas un nombre équivalent d'essais indépendants. Aucune nouvelle optimisation/expérience de direction.
