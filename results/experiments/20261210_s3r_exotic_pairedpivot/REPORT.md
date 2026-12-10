# H1-1031 — deux traversées du même pivot

43 464 clôtures de l'ancre partagée contre 43 773 pour les deux ancres libres sur 43 800 origines. En entraînement long, le test donne **55,700 %** contre **55,714 %** CUT, **55,712 %** avec deux ancres libres et **55,698 %** pour les ancres libres évaluées sur le même masque. IC mensuel de l'écart à CUT **[−0,116 ; +0,091] point**. En court, l'ancre partagée descend à 55,636 %, contre 55,693 % pour les ancres libres au même masque.

Le Brier, qui mesure la qualité des probabilités, diminue légèrement (0,245632 contre 0,245642 CUT), mais le témoin libre et la règle miroir le réduisent davantage. Le partage d'ancre n'est pas promu. [Protocole avant fit](https://github.com/goldaj/trame-chartist-research/commit/e0b433922d75e80afe6962c1b72006b21e866c23), deux exécutions identiques, réserve fermée. Reproduction : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/pairedpivot_h1_1031.py /tmp/trame-h1031`.
