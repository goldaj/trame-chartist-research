# D1-48 · PUNCTUATION : le placement des chocs ne bat pas TWIN

[Protocole gelé](https://github.com/goldaj/trame-chartist-research/blob/084241dfe16c1c5ac49d6fd494d128a396450c7a/research/s3r_d1/PROTOCOL_48_PUNCTUATION_D1.md) · [Code](../../../research/s3r_d1/punctuation.py) · [Mesures](metrics.json).

Sur les mêmes 1 826 origines D1 2017–21, les cinq champs de chocs intrajournaliers sont à **53,52 %** de précision équilibrée contre **54,52 %** pour TWIN, écart −1,00 point, IC apparié 95 % [−2,59 ; +0,52]. La version sans ordre atteint 53,90 % et le témoin permuté 53,33 %. PUNCTUATION ne dépasse TWIN sur aucune des cinq années ; aucun des trois seuils corrigés n'est franchi. Le témoin à ordre mélangé a le meilleur Brier brut (0,247407 contre 0,247736 pour TWIN), sans validation ni promotion. Mesures par année dans le JSON.

Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.punctuation --out daily48`. CPU, Python 3.12.16, NumPy 2.3.5, Bitstamp historique épinglé. Fixtures de signe, ancienneté, alternance, permutation et invariances ; deux répétitions identiques octet pour octet. Aucun prix ni prévision par date publié, réserve intacte, aucun usage de trading.
