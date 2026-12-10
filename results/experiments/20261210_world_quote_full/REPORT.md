# WORLD · Le mot ETH/BTC entier est presque reconstructible des deux cotations USDT

Sur **5 806 fenêtres horaires** simultanées, on compare les trois champs du mot ETH/BTC direct (dernier signe, efficacité, premier retournement) à deux lectures.

| Lecture | Même dernier signe | Même mot entier | Mot différent malgré le même dernier signe |
|---|---:|---:|---:|
| ETH/USDT brut | 71,79 % | 39,08 % | 1 899 |
| ETH/USDT moins BTC/USDT en log | 98,66 % | 96,45 % | 128 |

Les 78 désaccords de signe du ratio synthétique sont tous dans la tranche de mouvement ETH/BTC direct sous environ 0,1 %. Même hors de cette tranche, les autres champs peuvent différer : sur 1 502 fenêtres à partir d’environ 0,5 %, 27 mots diffèrent malgré un signe identique. Ce support est celui où les trois séries de prix sont simultanées (sans exiger un prochain mot et sans exclusion Bitstamp), donc il diffère légèrement du support de prédiction précédent.

Si le token monde contient déjà ETH/USDT et BTC/USDT, ajouter ETH/BTC en bloc indépendant risque de compter deux fois une partie du même signal. Garder la relation explicite, distinguer le résidu du bloc, et tester toute valeur ajoutée sur les mêmes dates. La comparaison ne conclut ni à une opportunité de marché ni à un gain de prévision. Aucun fit ; deux lectures identiques. Reproduction : `PYTHONPATH=. python research/trame_parallel/world_quote_full.py`.
