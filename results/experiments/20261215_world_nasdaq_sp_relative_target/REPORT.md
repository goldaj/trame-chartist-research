# WORLD · Le ratio Nasdaq/S&P est moins difficile sur ce lot, sans gain robuste

Cibles séparées à la prochaine séance commune. Même apprentissage (491 séances 2017–18), mêmes 756 séances test 2019–21, mêmes inputs de base et règles de modèle. Aucune valeur manquante interpolée. Les prix de [Nasdaq COMP](https://indexes.nasdaq.com/Index/History/COMP) et du [S&P 500](https://fred.stlouisfed.org/series/SP500) ne sont pas redistribués.

| Cible | Retours seuls 2019–21 | Boucle stricte 2019–21 | Boucle libre 2019–21 | Boucle stricte 2021 |
|---|---:|---:|---:|---:|
| Nasdaq Composite | 46,705 % | 49,318 % | 46,686 % | 48,939 % |
| S&P 500 | 48,297 % | 47,705 % | 48,569 % | 47,462 % |
| Rapport Nasdaq/S&P | 50,588 % | 51,618 % | 48,854 % | 48,426 % |

Sur le ratio, le gain de la boucle stricte est **+1,030 point** (IC95 mensuel [−1,159 ; +3,341]) et reste sous 50 % sur les 251 séances 2021. Sur Nasdaq seule, la boucle stricte récupère +2,613 points, mais le niveau absolu reste sous la constante à 50 %. La cible relative ne donne donc pas de gain robuste ici, et elle ne prédit pas la direction du BTC. Rejouer depuis le corpus avec le chargeur du [pilote H1 Nasdaq–S&P](../20261215_h1_nasdaq_sp500_relative/check.py), le décodeur [GLD](../20261215_world_gld_epoch_pool/check.py) et leurs sources épinglées. Ni réserve ni données individuelles exportées.
