# D1-819 · WORLDVOL

**Le quatrième bloc, la pente VIX3M/VIX, ne consolide pas l’avance nominale du token monde quotidien.** Les [clôtures VIX](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv) et [VIX3M](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX3M_History.csv) sont prises sur les séances communes. Chaque impression n’est autorisée qu’à 00:00 UTC deux dates calendaires plus tard (convention prudente, pas une preuve d’heure de réception). Sept séances différentes alimentent chaque mot, sans faire d’un week-end deux nouveaux points. Les 176 dates TRAIN contiennent 121 séances différentes ; les 275 dates d’évaluation n’en contiennent que 191. Âge maximum observé trois jours après le seuil autorisant la séance.

| Modèle sur les mêmes 275 dates | Précision équilibrée |
|---|---:|
| TWIN gelé | 56,34 % |
| Trois marchés, relations de WORLDSTATE | 57,42 % |
| Bloc de volatilité seul | 53,43 % |
| Trois marchés + âge et état du bloc volatilité | 56,69 % |
| Trois marchés + bloc volatilité additif | 52,69 % |
| Quatre blocs, relations avec volatilité retardée d’une semaine | 54,14 % |
| Quatre blocs, relations véritablement asynchrones | 51,62 % |

L’extension avec relations perd **5,80 points** contre les trois marchés (IC95 % par mois **[−14,11 ; +1,09]**, neuf mois), avec un Brier de 0,25074 contre 0,24951. Elle ne bat pas son témoin macro retardé. Le score ponctuel ne démontre pas une dégradation universelle ; il suffit à ne pas retenir cette combinaison. Pas de nouveau découpage canonique : le bloc est lu avec le même parseur de WORLDSTATE. La pente de volatilité n’est ni le cours du S&P 500 ni un communiqué macro ; elle ne remplace pas ces futures sources. Aucun essai on-chain, aucun accès à la réserve ou ordre.

[Protocole préalable](PROTOCOL.md) · [Code](../../../research/token_grammar/worldvol_d1_819.py) · [Métriques et empreintes](metrics.json). Deux répliques concordantes. Seuls agrégats, hashes et code publiés.
```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/worldvol_d1_819.py /tmp/trame-worldvol-d1
```
