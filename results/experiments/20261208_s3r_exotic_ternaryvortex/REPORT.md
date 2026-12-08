# H1-707 TERNARYVORTEX — circulation entre signes de corps et de mèche

**Pas de gain.** Suivre le sens des passages dans l'alphabet cyclique à trois symboles donne 55,7095 % quand les deux voix se croisent, et 55,7093 % quand elles restent séparées. La représentation change pourtant sur 42 896 des 43 056 origines ajustées.

| Variante | Équilibrée | Brier | Corrections / dégradations |
|---|---:|---:|---:|
| CUT | 55,7143 % | 0,245642 | 0 / 0 |
| Marges seules | 55,6874 % | 0,245603 | 315 / 329 |
| Croisement décalé | 55,6878 % | 0,245606 | 341 / 355 |
| Voix séparées | 55,7093 % | 0,245603 | 338 / 343 |
| Croisement réel | 55,7095 % | 0,245604 | 348 / 353 |

43 800 origines, 43 056 ajustées ; 42 346 ont une circulation nette non nulle dans au moins un sens de croisement. Par rapport à CUT, −0,005 point, IC mensuel 95 % [−0,141 ; +0,125] ; par rapport aux voix séparées +0,00025 [−0,078 ; +0,082]. La circulation désigne le pas dans un vocabulaire cyclique, pas une hausse ou baisse de prix en soi. Le croisement décalé conserve une fenêtre fermée et ne constitue pas un candidat live.

[Protocole préalable](PROTOCOL.md) · [métriques](metrics.json) · [code](../../../research/token_grammar/ternaryvortex_h1.py). Python 3.12.16 / NumPy 2.3.5. Depuis la racine : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.ternaryvortex_h1 sortie`. Vérifié : inversion du signe du cycle, immobilité zéro, mutation future neutre. Replays 1,60 et 1,64 s, exacts pour le JSON et les archives privées. Pas de nouveau repère, réserve 2022–26 fermée, aucun ordre ni rentabilité.