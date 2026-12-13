# Le premier passage se perd dans la bougie, pas dans l'agrégation Binance sur ce jour

Sur les **1 440 minutes** du 3 janvier 2019, le cumul des quantités signées par côté preneur franchit ±1 BTC dans **1 386 minutes**. Brut et agrégé donnent **1 386/1 386** premières fermetures à la même milliseconde et avec le même signe. Les 54 minutes sans fermeture concordent aussi. Les sommes finales sont identiques dans les 1 440 minutes ; aucune ligne invalidée détectée.

En revanche, le témoin qui ne voit que le solde de fin de minute franchit le seuil dans **1 167** minutes. Il manque **219** excursions effectivement observées et, parmi les 1 167 signaux qu’il émet à la clôture, **314 (26,9 %)** ont le signe opposé au premier passage. Ce ne sont ni des erreurs du modèle CUT ni une promesse de prédiction : on mesure le contenu conservé par différentes représentations.

Le seuil reste fixe. Pour cette grammaire sur cette journée, le fichier agrégé suffit à préserver le premier passage ; ne pas payer le coût du brut ni le traiter comme un autre capteur sans vérifier une seconde période. La granularité événementielle est utile ici pour représenter l'ordre, mais un backtest devrait comparer **le flux final et le premier passage au même âge**, avec horodatage de réception qualifié et mêmes origines. Il n'y a qu'une place et une seule journée ; le temps est celui des événements archivés.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json) · [Rapprochement WORLD](../20261213_world_binance_raw_vs_aggregate/REPORT.md). Deux exécutions identiques : `python run.py raw.zip raw.zip.CHECKSUM aggregate.zip`. Aucun prix, cible, score ou chronologie individuelle publié.
