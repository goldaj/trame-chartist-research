# VALID — Le meilleur témoin mèche de D1-1048 ne passe pas la correction

Deux relectures des sorties gelées donnent **55,707 % à J+1** pour la variante mèche entraînée sur 2015–16, contre **54,521 % pour TWIN**. Sur 1 826 jours, elle répare 89 décisions et en dégrade 66 ; Brier inférieur de 0,000407. Elle reste nominalement devant lorsqu’on retire une année (+0,769 à +1,513 point), mais le gain se concentre en 2019 et 2021 (+2,759 et +2,728 points). 2017 et 2020 sont en retrait.

L’intervalle bilatéral à 95 % sur le gain est **[−0,121 ; +2,469] points**. La borne unilatérale brute est +0,088 point, puis devient **−0,726 point** en tenant compte des 25 bras examinés dans ce seul pilote. Aucun des 25 ne passe cette correction. Le témoin mèche à historique plus long ne reproduit pas l’avantage : 54,563 % sur TRAIN 2013–16 et 54,190 % avec 2012. À ne pas promouvoir sur le même MONITOR. Ce test ne couvre pas l’ensemble des sélections TRAME et ne constitue pas une confirmation indépendante.

Reproduction : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/trame_parallel/valid_transposition_wick_leaveyear.py a` puis `b`, avec les sorties privées du pilote. Aucun réajustement ni accès à la réserve.
