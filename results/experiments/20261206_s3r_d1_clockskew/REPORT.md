# D1-47 · CLOCKSKEW : répartir l'énergie signée par heure UTC n'améliore pas TWIN

[Protocole gelé](https://github.com/goldaj/trame-chartist-research/blob/4d8f93749b5e96ad08118fe7b269f8c7db2ef55c/research/s3r_d1/PROTOCOL_47_CLOCKSKEW_D1.md) · [Code](../../../research/s3r_d1/clockskew.py) · [Mesures](metrics.json).

Sur les mêmes 1 826 origines D1 2017–21, la répartition des carrés signés par blocs de six heures atteint **54,29 %** de précision équilibrée contre **54,52 %** pour TWIN, écart −0,23 point, IC apparié 95 % [−1,20 ; +0,72]. Le bras frugal atteint 54,29 %, l'énergie non signée 53,44 %. Le témoin à blocs tournés selon la date affiche **55,37 %**, supérieur à deux décimales au meilleur candidat brut antérieur, mais c'est un témoin et non une évidence que la tranche UTC porte le signal. CLOCKSKEW ne bat ce témoin qu'une année sur cinq ; aucun des trois seuils corrigés n'est franchi. Le témoin n'est ni promu ni retuné. Brier et comparaisons par année dans le JSON.

Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.clockskew --out daily47`. CPU, Python 3.12.16, NumPy 2.3.5, Bitstamp historique épinglé. Fixtures énergie et rotation, invariances prix et futur ; deux exécutions identiques octet pour octet (métriques et archive privée). Aucun prix ni prévision par date publié, réserve intacte, aucun usage de trading.
