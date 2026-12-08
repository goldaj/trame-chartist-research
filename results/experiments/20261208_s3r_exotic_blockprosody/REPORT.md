# H1-557 BLOCKPROSODY — résultat exploratoire

Le rythme de douze intervalles observés entre blocs ajoute des champs qui n’utilisent pas le prix. Sur **10 660 heures ajustables** réparties sur 15 mois, **10 164 mots** diffèrent du témoin qui permute les mêmes écarts temporels. 88 décisions changent face aux marges réseau (ancienneté et dispersion incluses).

À couverture égale : **56,918 %** contre **56,919 % CUT**, 56,938 % témoin et 57,049 % marges réseau. Sur les 43 800 origines, repli inclus : 55,714 % aux arrondis près, comme CUT ; Brier pratiquement identique. IC95 de l'écart vs CUT sur support [−0,146 ; +0,153] point. Ni nouveau gain établi ni preuve que les heures couvertes sont indépendantes.

[Protocole préalable](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/blockprosody_h1.py). Cache H1-393 déjà épinglé, aucune requête supplémentaire. Relecture : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/blockprosody_h1.py --cache exotic393/private/tape.csv --out exotic557/a` et dossier `b`, fichiers identiques. SHA-256 des prévisions privées `6449f2da5f84ccfc07c2477455fd8c2b1bdbcf845ed314e880f61d5a8be8837f`. Réserve 2022–26 fermée, aucun ordre.
