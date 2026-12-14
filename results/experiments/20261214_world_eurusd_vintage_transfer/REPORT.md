# EUR/USD · Le témoin simple monte à 54 % à J+1 en 2021, sans gain robuste à la durée

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json)

| Horizon | TRAIN | N TRAIN | N test 2021 | Rendements seuls | Retour strict | Premier retour simple |
|---|---|---:|---:|---:|---:|---:|
| H1 | 2019_match | 3207 | 1490 | 50.450 % | 50.395 % | 50.183 % |
| H1 | 2020_match | 3207 | 1490 | 48.180 % | 49.309 % | 48.450 % |
| H1 | 2019_and_2020 | 7810 | 1490 | 49.585 % | 49.928 % | 49.850 % |
| D1 | 2019_match | 221 | 225 | 48.913 % | 51.621 % | 53.913 % |
| D1 | 2020_match | 221 | 225 | 48.182 % | 49.170 % | 54.150 % |
| D1 | 2019_and_2020 | 465 | 225 | 48.755 % | 47.905 % | 46.976 % |

**H+1 :** à nombre égal, les rendements seuls ajustés sur la fin de 2019 font 50,450 %, contre 48,180 % en 2020. Les deux années réunies font 49,585 % ; la hausse ponctuelle avec le retour strict en 2020 reste sous 50 %. L’écart d’entraînement ne prouve pas une valeur propre des tokens.

**J+1 :** le retour simple fait 53,913 % et 54,150 % avec deux TRAIN de 221 cas, et dépasse son propre comparateur de +5,000 et +5,968 points. Pour le TRAIN 2020, cela représente 32 corrections et 18 dégradations face à la référence récente ; quantile 5 % du delta mensuel +1,373 point **contre cette référence (48,182 %)**, pas contre une BA de 50 % ou 60 %. Les deux entraînements partagent le même test et ne constituent pas deux validations indépendantes. Avec les 465 exemples des deux années, le même témoin baisse à 46,976 %. Sur le pilote différent du S2 2020, le retour simple ne faisait que 46,875 %. Ne pas promouvoir.

Les 1 490 heures et 225 prochaines ancres ouvrées de 2021 sont identiques dans toutes les lignes. Les ±24 h ne sont pas imposés aux transitions du vendredi. Le code reprend les trois archives officielles contrôlées, sans joindre un autre fournisseur ni sauter un manque. Une contre-épreuve pertinente garderait la règle simple et fixerait une validation différente avant les résultats. `python check.py DOSSIER_DES_TROIS_ARCHIVES` ; aucun prix ou décision unitaire publié, aucune réserve.
