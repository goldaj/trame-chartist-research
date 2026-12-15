# WORLD · Le ratio USD/JPY canadien n’améliore pas robustement le taux Tokyo

Cible : prochain point milieu USD/JPY à 17 h JST de la [Banque du Japon](https://www.boj.or.jp/en/statistics/market/forex/fxdaily/index.htm). Bloc Canada : ratio de deux [moyennes indicatives](https://www.bankofcanada.ca/rates/exchange/background-information-on-foreign-exchange-rates/), admis à J+2 UTC, comparé aux **mêmes anciennes dates Tokyo**, pas au même instant de marché. 1 094 dates communes de mesure ; après exigences de fenêtre, 606 cas d’apprentissage et **455** cas de test. L'agrégat contient une origine de fin 2020 dont le label tombe en 2021, qui est volontairement absente des deux sous-lots annuels.

| Bras | 2020–21 | 2020 | 2021 |
|---|---:|---:|---:|
| Retours Tokyo seuls | 49,579 % | 47,580 % | 52,619 % |
| Plus horloge Canada | 51,809 % | 54,337 % | 49,652 % |
| Plus retours Canada | 52,829 % | 56,151 % | 49,800 % |
| Témoin Tokyo aux mêmes anciennes dates | 50,048 % | 50,266 % | 50,115 % |
| Plus différence Canada–Tokyo | 53,114 % | 56,147 % | 50,452 % |

Le meilleur point dépasse l'horloge de **1,305 point**, mais l'IC95 mensuel [−2,478 ; +4,939] ne confirme rien. En 2021, il perd 2,167 points face au modèle Tokyo simple. Aucun accès à l'heure historique de réception : conclusion de transfert relative à ces moyennes, pas direction BTC ni résultat de trading. Mutation des valeurs non admises vérifiée, réserve fermée, aucun prix ou résultat par séance publié.
