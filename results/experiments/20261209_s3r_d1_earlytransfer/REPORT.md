# D1-747 · EARLYTRANSFER — 2012 aide un découpage et pénalise l’autre

On ajoute 2012 à deux grammaires gelées. Toutes les corrections sont appliquées seulement après fermeture, donc la ligne INVERSIONCHAIN sans 2012 prend ici le décodeur conditionnel et ne reproduit pas l’ajustement global initial. Avec le filtre d’activité strict, **117 jours de 2012** entrent au TRAIN, dont **23 fermetures** pour la résolution des votes et **116** pour la chaîne d’amplitudes. Le MONITOR ne change pas.

| Même MONITOR, 1 826 jours | Sans 2012 | Tout 2012 admissible | 2012 strict |
|---|---:|---:|---:|
| TWIN | 54,521 % | 54,521 % | 54,521 % |
| BALLOTRESOLVE | 54,368 % | 55,021 % | 54,851 % |
| INVERSIONCHAIN | 53,978 % | 53,622 % | 53,698 % |

BALLOTRESOLVE gagne **+0,483 point** avec 2012 strict face au même décodeur sans 2012 (IC [ +0,114 ; +0,891 ]), mais reste incertain face à TWIN (**+0,331 point**, IC [−0,282 ; +0,971]). INVERSIONCHAIN perd **0,280 point** sur le contraste correspondant (IC [−0,559 ; −0,022]). Ainsi, l’ajout de l’année ancienne ne fonctionne pas de façon uniforme. Le bras « tout 2012 » à 55,021 % est un résultat exploratoire et ne doit pas servir à sélectionner le filtre sur ce même lot. Aucune confirmation indépendante.

[Protocole avant exécution](PROTOCOL.md), [code](../../../research/token_grammar/earlytransfer_d1_747.py), [agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/earlytransfer_d1_747.py d1_747/a`. Pas d'ordre, réserve fermée, coupe inchangée.
