# H1-559 CARRYTRANSITION — résultat exploratoire

L’ordre d’opposition entre les signes de surprises de financement BTC et ETH modifie **5 896/16 080 mots ajustables** contre le témoin tourné, et 151 décisions. Il y a **2 012 échéances distinctes** : les répétitions horaires ne sont pas de nouvelles échéances.  

Précision équilibrée **55,700 %** contre **55,630 % témoin tourné**, **55,686 % marges** et **55,714 % CUT**. Face au témoin tourné : +0,070 point, IC95 [+0,020 ; +0,125]. Face aux marges, +0,014 point, IC95 [−0,033 ; +0,065] ; face à CUT, −0,014 point, IC95 [−0,110 ; +0,081]. Le témoin déphasé est moins bon mais ni l’amélioration sur les marges ni celle sur CUT n’est établie. Brier 0,245662 vs 0,245642 CUT.

[Protocole préalable](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/carrytransition_h1.py). Bitstamp BTC/USD, 43 800 origines, réserve 2022–26 fermée. Relecture : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/carrytransition_h1.py exotic559/a` et dossier `b`, fichiers identiques. SHA-256 des prévisions privées `2fd1b1d338361212618b5a897595202728b283355732f6893a20eacf545d5283`. Aucun ordre.
