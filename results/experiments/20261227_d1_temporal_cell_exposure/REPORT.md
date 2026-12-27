# Exposition temporelle des cellules J+1

Protocole vérifié avant calcul : [`958cc53d575b08ed1e443b365f0acf4be374598d`](https://github.com/goldaj/trame-chartist-research/blob/958cc53d575b08ed1e443b365f0acf4be374598d/results/experiments/20261227_d1_temporal_cell_exposure/PROTOCOL.md). 9 bras × 6 fenêtres = 54 ajustements/rejeux, 2012–2021 seulement, empreinte vérifiée, fixtures PASS et budget 4919 ms. Pas de nouveau téléchargement. Les scores LAST/BAG/WORD uniformes reproduisent le pilote à même support.

| Fenêtre | Grammaire | Uniforme BA % | Exposition BA % | Placebo BA % | Borne gain expos. vs uniforme pp | Changements | Réparations / dommages |
|---|---|---:|---:|---:|---:|---:|---:|
| 2015–2015 | LAST | 44.059 | 55.941 | 44.059 | 3.561 | 365 | 204 / 161 |
| 2015–2015 | BAG | 55.986 | 49.728 | 55.986 | -14.795 | 242 | 112 / 130 |
| 2015–2015 | WORD | 46.101 | 44.954 | 46.334 | -2.535 | 8 | 2 / 6 |
| 2016–2016 | LAST | 53.068 | 53.068 | 53.068 | 0.000 | 0 | 0 / 0 |
| 2016–2016 | BAG | 55.110 | 48.297 | 55.110 | -12.194 | 172 | 71 / 101 |
| 2016–2016 | WORD | 55.110 | 53.755 | 56.062 | -3.082 | 9 | 2 / 7 |
| 2017–2017 | LAST | 46.597 | 46.597 | 46.597 | 0.000 | 0 | 0 / 0 |
| 2017–2017 | BAG | 47.288 | 44.738 | 50.389 | -7.903 | 234 | 111 / 123 |
| 2017–2017 | WORD | 51.238 | 51.453 | 52.482 | -0.661 | 4 | 2 / 2 |
| 2018–2018 | LAST | 55.632 | 55.632 | 44.368 | 0.000 | 0 | 0 / 0 |
| 2018–2018 | BAG | 47.965 | 52.948 | 48.438 | 1.395 | 278 | 146 / 132 |
| 2018–2018 | WORD | 51.689 | 52.301 | 52.011 | -0.823 | 12 | 7 / 5 |
| 2019–2019 | LAST | 51.005 | 51.005 | 51.005 | 0.000 | 0 | 0 / 0 |
| 2019–2019 | BAG | 53.794 | 47.534 | 52.466 | -10.961 | 249 | 115 / 134 |
| 2019–2019 | WORD | 56.623 | 55.261 | 53.665 | -3.263 | 15 | 5 / 10 |
| 2020–2021 | LAST | 57.362 | 57.362 | 57.362 | 0.000 | 0 | 0 / 0 |
| 2020–2021 | BAG | 50.398 | 52.572 | 50.398 | -2.548 | 512 | 275 / 237 |
| 2020–2021 | WORD | 49.355 | 49.079 | 49.226 | -1.053 | 10 | 4 / 6 |

## Interprétation

- Réduire l'exposition d'une cellule ne suffit pas. En 2020/21, la pondération LAST laisse exactement les 731 décisions identiques ; BAG reste inférieur à LAST malgré amélioration descriptive sur sa version uniforme. WORD est presque inchangé. Aucun bras ne dépasse LAST sur cette fenêtre.
- 2015 : LAST-EXPOSURE inverse toutes les décisions du témoin faible (204 réparations, 161 dommages), +11,882 pp, borne descriptive +3,561 pp. Pas de transport ; aucun nouveau signal directionnel démontré par cette inversion globale. En 2018, BAG gagne relativement à BAG-UNIFORM (borne +1,395 pp) mais reste sous LAST ; le placebo LAST inverse aussi toutes les décisions. Orientation de TRAIN fragile.
- Effective size de Kish descriptive en 2020/21 : LAST 2331, BAG 1822, WORD 2863 pour 2913 origines TRAIN. Ce n'est pas le nombre de observations indépendantes. Les répétitions de WORD au sein d'un bloc sont rares ; corriger cette redondance ne répare donc pas la rareté des mots.
- La pondération utilise les étiquettes TRAIN uniquement, l'origine TEST n'a pas besoin de connaître la classe. L'égalité de masse par cellule-classe-bloc change la distribution conditionnelle estimée, pas une simple correction de variance. Pas de prétention à corriger un biais identifié. Les fenêtres sont exploratoires réutilisées, le placebo unique ne constitue pas un test de randomisation complet.
- Aucun 60 % confirmé, aucune promotion, aucun appariement à TWIN sans ses vecteurs. Réserve fermée. Ne pas retuner les poids de ce lot. Code, résultats agrégés et protocole reproductibles sans diffuser données brutes ni décisions par cas.
