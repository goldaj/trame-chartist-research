# J+1 : le registre BTC/ETH ne confirme pas son gain local

| TRAIN | Test | TWIN | FIFO | Premier + | ETH permuté |
|---|---|---:|---:|---:|---:|
| 2017–19 (1 063) | 2020, 366 j | 56,696 % | 55,219 % | 56,460 % | 57,817 % |
| 2017–19 | 2021, 364 j | 55,838 % | 56,657 % | 55,570 % | 53,933 % |
| 2020 (364) | 2021, 364 j | 55,838 % | 55,838 % | 52,504 % | 53,383 % |

Le +0,819 point de FIFO en 2021 correspond à 15 réparations, 12 dégradations ; Q05 de l’écart **−0,574 point**. Brier 0,248556 contre 0,249992 TWIN. En apprentissage court, 4 réparations/4 dégradations : le gain disparaît. Le gain du témoin permuté 2020 (+1,121 point) a lui aussi une borne négative et ne transfère pas.

361 fenêtres complètes en 2021, 345 émissions FIFO, seulement 82 premières occurrences non simultanées ; la permutation change 171 frontières et il y a 28 différences de décisions FIFO/premier + avec TRAIN long. Ne pas attribuer le gain à la seule lettre : mêmes observations, mais témoins de contenu et de cadence non simultanément appariés. Aucun candidat retenu. Réserve fermée.

Rejouer `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py <Kraken_BTC_H1_pre_2022> <Kraken_ETH_H1_pre_2022> <TWIN_pre_2022>`. Empreintes contrôlées dans le script.