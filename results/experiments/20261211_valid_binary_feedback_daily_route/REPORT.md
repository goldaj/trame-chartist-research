# VALID — Le routeur XOR quotidien reste exploratoire

Deux relectures identiques. Le routeur retrouve **55,029 % contre 54,521 % pour TWIN** à J+1. Il répare 39 décisions et en dégrade 31, toutes parmi les 636 clôtures ; les 1 190 autres prédictions sont exactement égales à TWIN. Le Brier se dégrade de 0,000095.

L’avantage brut +0,508 point reste positif si l’on retire n’importe quelle année (+0,274 à +0,739), mais l’intervalle par mois est **[−0,457 ; +1,425] points**. La borne inférieure après correction des 25 bras est −0,919 point. Contre le même routeur sans surcoût ni profondeur, le gain tombe à +0,271 point (13 réparations, huit nouvelles erreurs), IC [−0,170 ; +0,716]. Le routeur ne passe donc ni le test contre TWIN ni l’attribution des champs. Ne pas réoptimiser sur MONITOR.

Reproduction : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/trame_parallel/valid_binary_feedback_daily_route.py a` puis `b`, avec sorties privées D1-1055. Pas de nouvel ajustement ni accès à la réserve.
