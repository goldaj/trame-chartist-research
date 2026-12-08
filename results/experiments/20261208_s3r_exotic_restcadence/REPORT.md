# H1-540 RESTCADENCE

Coder le signe de la reprise après une série de repos, avec sa durée et un état ouvert si la série atteint la fin. 6,45 % des unités sont des repos ; 3 156 des 43 056 fenêtres ajustables se terminent en repos. Déphaser le masque change 9 332 fenêtres (21,67 %). Les champs de reprise changent 28 décisions vs marges ; le poids de durée ne change aucune direction.

BA : **55,697 %** pour les reprises authentiques, 55,697 % sans poids de durée, 55,674 % après déphasage, 55,678 % pour marges, 55,714 % CUT. Écart vs rotation +0,023 point, IC95 apparié par mois [+0,003 ; +0,046] ; contre CUT −0,017 [−0,082 ; +0,056]. Brier 0,245637, pratiquement identique sans poids. Une petite différence avec le déphasage ne suffit pas à battre le repère.

[Protocole avant examen](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/restcadence_h1.py). Plis mensuels, seuil et repli CUT conservés. Fixtures et deux exécutions identiques, métriques et prédictions privées. Réserve 2022–26 fermée, aucun ordre.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/restcadence_h1.py exotic540/a` ; répéter avec `exotic540/b`.
