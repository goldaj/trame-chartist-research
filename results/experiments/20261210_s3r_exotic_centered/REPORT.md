# H1-1028 — retour centré avec repli

43 800 origines communes, dont 5 692 clôtures valides. En TRAIN long, précision équilibrée **55,720 % contre 55,714 % CUT** : +0,0056 point, intervalle mensuel à 95 % **[−0,071 ; +0,088]**. Le retour ordinaire atteint **55,734 %**, et la lecture à la huitième lettre **55,727 %**. En TRAIN court, le retour centré baisse à **55,527 %**, contre 55,589 % pour l'ordinaire. Ni le repli causal ni la nouvelle frontière ne sont promus.

Le mécanisme est identique à D1-930, donc pas de nouvelle grammaire dans le compteur. [Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/285ca7b39b7d02c69ce5fd9ae0d16504c17340e2) avant fit ; deux calculs identiques. Reproduction : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/centered_h1_1028.py /tmp/trame-h1028`. Aucune réserve ni publication par cas.
