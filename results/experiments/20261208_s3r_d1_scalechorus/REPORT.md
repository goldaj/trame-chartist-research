# D1-385 · SCALECHORUS : attendre l’accord de trois échelles ne rend pas le lendemain plus prévisible

Sur 1 706 fenêtres ajustables, 5 063 fragments se ferment et 36 (0,71 %) arrivent au terme de huit heures sans accord. Les coupures fixées par la veille n’ont un accord des trois échelles que dans 2 694 cas sur 5 062 (53,22 %), contre 99,29 % avec la coupe contemporaine. La règle synchronise bien les échelles, mais cet accord est en partie imposé par construction.

| Bras sur 1 826 jours | Direction J+1 équilibrée | Brier ↓ |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| Accord 1 h / 2 h / 4 h | 53,004 % | 0,247880 |
| Accord 2 h / 4 h | 53,088 % | 0,247692 |
| Coupures de la veille | 53,427 % | 0,247801 |
| Marges simples | 52,707 % | 0,247774 |

L’accord à trois échelles ne bat pas deux échelles (−0,084 point, IC apparié mensuel [−1,431 ; +1,307]) ni les coupures de la veille (−0,423 point, IC [−1,933 ; +1,110]). Il reste sous TWIN en brut (−1,517 point, IC [−3,220 ; +0,190]). La coordination des échelles ne suffit pas à prédire la direction à J+1.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/scalechorus_d1.py), [agrégats](metrics.json). Deux répliques identiques ; désaccord, limite de huit heures, préfixes et garde testés. La fixture de fragment ouvert a été corrigée avant lecture du jeu BTC. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/scalechorus_d1.py daily385/a`. Réserve fermée ; pas de sortie par origine.
