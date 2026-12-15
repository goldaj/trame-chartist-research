# VALID · Les signatures récurrentes ne choisissent pas les bonnes bascules J+1

1 094 jours TRAIN dont 134 désaccords. Sur les mêmes 366 jours de 2020 et 364 de 2021, les tables grossières (sens TWIN, avec ou sans nombre de modèles en désaccord) ne changent aucune décision. La table d'experts en désaccord **crée neuf erreurs et n'en répare aucune**.

| Précision équilibrée | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,70 % | 55,84 % |
| Table apprise sur TRAIN | 55,28 % | 55,03 % |
| Oracle rétrospectif qui ne distingue que les signatures exactes | 56,99 % | 56,39 % |
| Oracle rétrospectif qui connaît chaque réponse | 58,11 % | 58,29 % |

Le changement vaut −1,42 point en 2020 (IC95 % par mois −2,17 à −0,68) et −0,81 point en 2021 (−1,69 à 0,00). La signature exacte a assez d'exemples TRAIN pour 14/25 puis 15/22 désaccords. Même sans ce minimum, l'oracle par signature ne capte qu'environ un cinquième du potentiel supplémentaire de l'oracle libre de ce petit menu. Les trois experts utilisent la même famille de données de marché ; ce résultat n'écarte pas un routeur utilisant une observation indépendante. Ne pas réajuster les signatures sur ces dates.

Prévisions et seuils gelés ; cohorte sur l'origine UTC (l'origine fin décembre 2016 est exclue du TRAIN ainsi que les cibles non closes avant la coupure). Mutation des étiquettes hors TRAIN sans effet sur les choix. Aucun accès à la réserve ni export par date. Rejeu `python check.py <archive gelée>`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json).