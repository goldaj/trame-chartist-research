# H1-726 PRIORSHIFT : la correction de probabilité ne relève pas la direction
| Variante sur 43 800 origines | Exactitude équilibrée | Brier | Corrections / dégradations |
|---|---:|---:|---:|
| CUT + .25 erreur de calibration de la dernière semaine | 55,693 % | 0,245437 | 962 / 971 |
| Semaine précédente | 55,600 % | 0,245479 | 951 / 1 000 |
| Retrait de l'écart de prévision, sans étiquettes | 55,735 % | 0,245586 | 180 / 174 |
| CUT | 55,714 % | 0,245642 | référence |
43 126 heures ont deux semaines complètes dans le passé ; les 674 restantes se replient sur CUT. Pour le contraste primaire contre CUT : −0,021 point direction, IC 95 % apparié [−0,206 ; +0,160]. Le Brier nominalement meilleur du premier bras ne s'accompagne pas de meilleur classement directionnel au seuil fixe. Le résultat nominal de l'autre bras n'est pas une conclusion : pas de resélection après coup. Pas d'estimation statistique du contraste Brier dans ce cycle.
[Protocole avant analyse](PROTOCOL.md) · [Code](../../../research/token_grammar/priorshift_h1.py) · [Métriques](metrics.json). Deux reproductions identiques (0,65 et 0,51 s). `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/priorshift_h1.py OUT`. Aucun prix ou vecteur publié, réserve fermée.
