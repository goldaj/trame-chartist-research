# WORLD — Octobre 2016 : rupture de définition des stocks EIA

Deux relectures identiques. **Cinq éditions consécutives** qualifiées du 28 septembre au 26 octobre, soit **11 éditions 2016 vérifiées** au total. Trois des quatre comparaisons entre colonnes de semaine précédente correspondent à l’arrondi du PDF.

Le cas divergent est réel : pour la même semaine finissant le 30 septembre, la colonne « semaine précédente » du [13 octobre](https://www.eia.gov/petroleum/supply/weekly/archive/2016/2016_10_13/pdf/table1.pdf) est **30,6 millions de barils** plus basse que la colonne courante du [5 octobre](https://www.eia.gov/petroleum/supply/weekly/archive/2016/2016_10_05/pdf/table1.pdf). La note du 13 et [l’annonce contemporaine de l’EIA](https://www.eia.gov/todayinenergy/detail.php?id=28292) confirment l’exclusion, à partir de cette édition, des stocks détenus sur les sites de production. L’EIA avait aussi annoncé une série historique recalculée, mais cela ne permet pas de la réinjecter à la date d’observation.

Le delta hebdomadaire imprimé le 13 est positif ; soustraire la valeur publiée le 5 donnerait un delta négatif artificiel. Le futur token doit séparer ces régimes et utiliser le delta publié à l’intérieur de l’édition, jamais différencier deux niveaux à régime différent. Pas de modèle BTC.

Reproduction : `PYTHONPATH=. python research/trame_parallel/world_wpsr_pdf_block_oct_2016.py --fetch`, puis sans option. Comparaison de millésimes par extraction de la ligne Commercial, deuxième colonne du 13 moins première du 5 ; aucun niveau brut n’est republié.
