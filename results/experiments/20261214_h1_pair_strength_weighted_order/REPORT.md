# H1 · Ni dominance ni équilibre des amplitudes ne bonifie le vote

Sur 8 760 heures appariées de 2021 : CUT **53,807 %**, ordre seul **53,613 %**, dominance **53,587 %**, équilibre **53,602 %**. Les deux pondérations changent la représentation (7 954 heures non nulles contre 6 644), pas dans une direction utile : dominance répare 123 erreurs et en crée 142 ; équilibre 74 et 92. L'écart de chacun au repère n’est pas établi par le bootstrap par blocs, qui inclut zéro.

Par construction, token dominance + token équilibre = token ordre. Ces deux éléments ne fournissent donc ensemble qu’un contraste supplémentaire. Ce test n’est pas une réplication indépendante du vote d’ordre : mêmes heures et mêmes sources, nouvelles pondérations gelées avant calcul. Retenir CUT sur ce lot, ne pas multiplier les variantes de cette famille sans signal différent.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py 3600 TRAME_DATA` · [Protocole](PROTOCOL.md) · [Métriques](metrics.json).