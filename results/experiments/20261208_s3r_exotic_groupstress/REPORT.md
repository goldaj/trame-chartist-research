# H1-602 · GROUPSTRESS

À grammaire LEXICALGAPS identique, la correction donne plus de poids aux familles à plus forte erreur quadratique sur TRAIN. Familles : amplitude au-dessus/en dessous de la médiane TRAIN × dernier corps positif ou non. Réallocation unique, masses médianes de 21,9 à 27,0 %. Comparaison avec le poids par origine, la masse égale par famille, et les mêmes masses assignées en privilégiant à l’inverse les familles faciles.

**55,689 %** contre 55,714 % CUT et 55,678 % Ridge uniforme. Le bras favorisant les groupes faciles atteint aussi 55,689 % après arrondi, sans différence établie. Seulement 15 décisions changent contre Ridge uniforme ; gain de +0,011 point, IC95 [−0,003 ; +0,025]. Le pire groupe a un Brier de 0,246990, contre 0,246990 pour Ridge uniforme (après arrondi) et 0,246979 CUT : pas de bénéfice en calibration de groupe.

Équivalence pondération uniforme/Ridge vérifiée ; modification des labels hors TRAIN sans effet sur la prédiction de la fixture. Deux replays identiques métriques et archives privées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.groupstress_h1 exotic602/a`. Réserve fermée.

[Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/groupstress_h1.py)
