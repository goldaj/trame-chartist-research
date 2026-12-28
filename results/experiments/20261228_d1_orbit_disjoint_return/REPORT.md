# Retour d'orbite disjoint · J+1

[Protocole](PROTOCOL.md) · [Code](run.js) · [Métriques](metrics.json). Commit préalable `f1f6930a9f7f1bd5e61477ec4b031eee7fa9fb3e`. 66 évaluations (48 replays, 18 nouveaux bras), 48/48 BA anciennes reproduites, deux sorties identiques.

Qualification : 4 096 mots et 36 864 préfixes ; égalité stricte du dictionnaire disjoint avec une recherche naïve, invariance par complément, 15 188 masques distincts du retour glissant. Il ne s'agit pas d'une simple permutation d'un alphabet à frontières fixes. Sur le TEST récent, 303/731 masques changent, 442 sont des retours disjoints non identiques contre 599 retours glissants non identiques. Le témoin d'âge disjoint est limité aux catégories possibles 0, 4, ≥5 (dans les classes du protocole) ; lissage nominal inchangé.

| TEST | Origines | Masques différents | LAST | REL | DIS-AGE | DIS-REL | DIS-REL-AGE |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 141 | 44,059 | 47,497 | 43,492 | 53,247 | 50,706 |
| 2016 | 366 | 139 | 53,068 | 54,560 | 49,121 | 50,421 | 52,408 |
| 2017 | 365 | 151 | 46,597 | 47,937 | 48,899 | 51,576 | 50,808 |
| 2018 | 365 | 158 | 44,368 | 51,705 | 50,512 | 49,060 | 48,100 |
| 2019 | 365 | 154 | 51,005 | 51,038 | 49,657 | 49,274 | 47,183 |
| 2020–21 | 731 | 303 | 57,362 | 52,582 | 56,213 | 52,138 | 50,835 |

Sur 2020–21, DIS-REL 52,138 % contre LAST 57,362 %, 101 réparations / 142 erreurs nouvelles, borne basse -8,574 pp. Pour isoler la mécanique du recouvrement, la comparaison contre REL ordinaire donne une borne -2,685 pp, contre DIS-AGE -7,941 pp. DIS-REL-AGE est encore inférieur (50,835 %). En 2015, DIS-REL bat LAST et DIS-AGE (bornes +4,379 et +5,053 pp), mais non REL de façon établie (−0,226 pp) ; pas de transport. Les masques réellement modifiés ne constituent donc pas une information directionnelle robuste. Aucun candidat promu, aucun retuning, réserve fermée, CUT/TWIN non appariés.
