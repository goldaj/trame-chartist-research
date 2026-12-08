# D1-384 · GROUNDLENGTH : les frontières réelles ne battent pas les mêmes durées dans un autre ordre

Sur 1 706 fenêtres ajustables, une coupure par perte de niveau commun donne 2,69 fragments clos en moyenne et laisse un fragment ouvert de 3,96 heures d’âge. Inverser les longueurs des fragments déjà clos conserve leur distribution et l’âge ouvert exactement. Le témoin change l’ordre des durées dans 82,53 % des fenêtres.

| Bras sur 1 826 jours | Direction J+1 équilibrée | Brier ↓ |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| Coupures au niveau commun | 52,783 % | 0,247773 |
| Mêmes durées en ordre inverse | 53,199 % | 0,247738 |
| Longueurs de la veille | 52,715 % | 0,247803 |
| Marges simples | 52,707 % | 0,247774 |

L’écart entre coupe réelle et témoin à durée appariée vaut −0,415 point (IC apparié mensuel [−2,067 ; +1,383]). La coupe réelle perd −1,737 point contre TWIN (IC [−3,277 ; −0,042]). L’ordre effectif des frontières ne montre donc pas d’avantage à J+1 malgré un découpage bien différent.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/groundlength_d1.py), [agrégats](metrics.json). Deux répliques identiques ; garde, égalité des durées et inversion vérifiées. Une fixture d’alternance a été corrigée avant lecture du jeu BTC ; pas de changement de règle ou de seuil. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/groundlength_d1.py daily384/a`. Réserve fermée ; pas de sortie par origine.
