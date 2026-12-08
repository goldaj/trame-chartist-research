# H1-549 SPARSEPUNCT — résultat exploratoire

Même token que RECORDPUNCT, parcimonie par familles de champs plutôt qu’un Ridge seul. La pénalité choisie à l’avance active **5 groupes sur 177 possibilités groupe×pli**, 4 pour le témoin entrecroisé. Elle ramène les bascules vs CUT de 541 avec Ridge à 20, dont 10 différentes du témoin entrecroisé. La proximité de CUT est surtout un effet de suppression des corrections, pas une preuve de bonne sélection.

Précision équilibrée **55,710 %**, contre 55,705 % groupes mélangés, 55,704 % Ridge identique au cycle H1-547, 55,714 % CUT. Écart vs CUT −0,004 point, IC95 [−0,020 ; +0,006]. Brier 0,245645 contre 0,245631 Ridge et 0,245642 CUT. Aucune avance établie, ne pas sélectionner une pénalité sur ces mêmes cas.

[Protocole préalable](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/sparsepunct_h1.py). Bitstamp BTC/USD, 43 800 origines, réserve 2022–26 fermée. Relecture : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/sparsepunct_h1.py exotic549/a` et dossier `b`, fichiers identiques. SHA-256 des prévisions privées `08473e5e6d56bf4f13c52145161a8f0f2263ec3a94307736076be96bd548488c`. Aucun ordre.
