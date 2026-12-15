# D1 : savoir dans quelle moitié de la journée le volume se concentre ne suffit pas

Même modèle, mêmes journées, mêmes quatre autres champs. Le champ volume garde le signe et la même capacité, mais remplace le changement de volume total par le changement de concentration entre demi-journées. Comparaison aussi à des groupes alternés de deux heures et au déséquilibre de la dernière journée seule.

| Année | TWIN | Variation du volume total | Changement demi-journées | Changement groupes alternés | Dernière journée seule |
|---|---:|---:|---:|---:|---:|
| 2019 | 52,50 % | 51,70 % | 51,80 % | 49,13 % | 52,32 % |
| 2020 | 56,65 % | 60,055 % | 58,46 % | 59,28 % | 56,78 % |
| 2021 | 55,70 % | 55,68 % | 55,43 % | 55,68 % | 55,16 % |

Le changement de concentration modifie la catégorie du volume sur 311/320/303 jours, mais la décision de direction sur seulement 42/26/17. En 2020, contre la variation du volume total, il fait 10 réparations et 16 dégradations, différence −1,59 point, IC par mois [−4,29 ; +1,14]. Le score est même derrière le témoin alterné cette année et en 2021, tandis qu’il reste sous TWIN en 2019. Le gain de Brier en 2019 (0,249885 → 0,249673) s’inverse en 2020 et 2021. Pas de preuve qu’un choix de phase rigide rende le volume plus utile.

[Protocole](PROTOCOL.md), [code](check.py), [métriques](metrics.json). Trajet clos vérifié par préfixe et sur sommes synthétiques. Rejouer depuis le même dossier d’entrées gelées que le D1 signé, via `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python check.py`. Rien lu sur 2022–26 ; trois années exploratoires, aucun résultat individuel.
