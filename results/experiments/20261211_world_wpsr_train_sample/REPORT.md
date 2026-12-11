# WORLD — Brut commercial EIA : échantillon avant 2017

Deux relectures identiques. **Trois éditions d’origine qualifiées** sur quatre : [14 décembre](https://www.eia.gov/petroleum/supply/weekly/archive/2016/2016_12_14/wpsr_2016_12_14.php), [21 décembre](https://www.eia.gov/petroleum/supply/weekly/archive/2016/2016_12_21/wpsr_2016_12_21.php) et [29 décembre 2016](https://www.eia.gov/petroleum/supply/weekly/archive/2016/2016_12_29/wpsr_2016_12_29.php). Au 7 décembre, la récupération n’a pas rendu de réponse HTTP, ce n’est pas une preuve d’absence. Cohérence total = commercial hors réserve + réserve ; aucune différence imprimée inexpliquée, et les deux colonnes de semaine précédente correspondent aux éditions contiguës.

La dernière édition est bien un jeudi : avec la règle prudente, l’origine J admissible est le **31 décembre à 00 UTC**, et non le 30. Aucune heure réelle de mise en ligne prouvée. De premières hausses et baisses sont attestées sur les mêmes définitions que l’échantillon postérieur ; cela motive un inventaire TRAIN plus large, pas un score sur BTC.

Reproduction : `PYTHONPATH=. python research/trame_parallel/world_wpsr_train_sample.py --fetch` puis sans option. Sources et empreintes dans les métriques ; pas de prix ni de cibles de marché.
