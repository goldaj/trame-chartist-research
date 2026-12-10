# H1-1029 — dominance des amplitudes

20 215 clôtures de dominance, 28 963 clôtures par simple équilibre des signes et 14 308 communes, sur 43 800 origines. Le candidat obtient **55,752 %** contre **55,714 %** CUT, mais **55,764 %** pour sa seule durée. Écart long vs CUT +0,038 point, IC mensuel à 95 % [−0,055 ; +0,126]. Sur le masque commun, la dominance vaut 55,736 % contre 55,741 % pour l'équilibre des signes ; l'ordre s'inverse en TRAIN court, où les deux restent sous CUT. La règle complète vaut 55,540 % en court.

Le multiensemble ne suffit pas à déduire la frontière : elle dépend bien de l'ordre passé. Le mécanisme est recensé comme une coupe nouvelle, sans promotion du candidat. [Protocole avant fit](https://github.com/goldaj/trame-chartist-research/commit/3f5fb30b789c46d79955156b8421eee3f3dc63fa) ; deux calculs identiques. Reproduction : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/dominance_h1_1029.py /tmp/trame-h1029`. Réserve fermée ; sorties agrégées.
