# H+1 · Suffixe minimal de couverture
27 décembre 2026. **Union réelle et enveloppe donnent exactement les mêmes longueurs sur DEV.** Pas de gain établi. [Protocole avant fit](https://github.com/goldaj/trame-chartist-research/blob/d9907db66394d6fa9704d5e4b66155cc46ffd30a/results/experiments/20261227_h1_range_cover_suffix/PROTOCOL.md), [runner](run.py), [agrégats et SHA-256](metrics.json).

16 fichiers natifs BTC/USD Bitstamp H1 (2018 et quatre mois 2019), hashes vérifiés, 8727 TRAIN et 2862 DEV, 1468 non-hausses/1394 hausses, aucun volume nul après chauffe. Empreinte SHA256 dates:labels DEV f8fe6e18483ab27474bf28a167c889d60c0e198d2ec3d48e832951e4daf84299. Premier run interrompu **avant fit** sur tri de tableaux NumPy dans fixture, corrigé en triant les tuples de valeurs ; règle inchangée. Fixtures PASS, deux exécutions identiques, puis ajout des comptes descriptifs TRAIN de divergence (sans effet modèle/règle), deux sorties finales identiques. Python/NumPy cloud un fil.

| Bras | BA % | Août–sept % | Nov–déc % | UNION − bras (pts) | Borne basse (pts) | Réparations UNION | Dégradations UNION |
|---|---:|---:|---:|---:|---:|---:|---:|
| BASE | 54.322 | 52.315 | 56.344 | 0.124 | -0.765 | 158 | 155 |
| DURATION | 54.282 | 53.054 | 55.510 | 0.163 | -0.747 | 126 | 122 |
| FIXE | 54.293 | 53.032 | 55.576 | 0.153 | -0.798 | 162 | 158 |
| UNION | 54.446 | 53.815 | 55.094 | 0.000 | 0.000 | 0 | 0 |
| HULL | 54.517 | 53.888 | 55.165 | -0.072 | -0.179 | 1 | 3 |
| LAG | 54.370 | 53.267 | 55.505 | 0.075 | -0.897 | 192 | 190 |

**Frontières :** union et hull diffèrent sur 2/8727 TRAIN, 0/2862 DEV. Les tokens géométriques UNION restent ouverts (pas de couverture dans 8 pas) sur 788/2862 = 27,53 %. La légère différence de prédiction UNION/HULL (deux réponses nettes, quatre décisions changées) vient de l'entraînement, pas d'un nouveau découpage DEV. UNION 54,4455 % contre BASE 54,3217 % (+0,124 point, borne -0,765), FIXE 54,2930 %, DURATION 54,2822 %, HULL 54,5173 %, LAG 54,3702 %. Aucun gain établi, ne pas retuner. Deux intervalles abstraits séparés rendent l'union distincte de l'enveloppe (fixture) ; sur ces bougies voisines l'information est presque redondante. CUT 55,308 % historique 2020/21, dates distinctes, repère seulement. Aucun 60 % confirmé.

Reproduction : `python run.py RACINE_USD_2018_T1T2 RACINE_USD_2018_T3 RACINE_USD_2018_T4 RACINE_USD_2019` (JSON mensuels HASHES). Pas de prix brut, poids, prévision individuelle, accès réserve ou ordre.
