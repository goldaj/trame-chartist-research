# H1-712 INKTURNSTILE — un sommet d'amplitude déclenche une lecture suivante

**Petit gain nominal, pas établi.** Déclencher la lecture après un sommet d'amplitude locale donne 55,741 % contre 55,714 % CUT. Par rapport à CUT, le candidat corrige 406 décisions et en dégrade 396, sur 43 800 origines.

| Variante | Équilibrée | Brier | Corrections / dégradations |
|---|---:|---:|---:|
| CUT | 55,714 % | 0,245642 | 0 / 0 |
| Marges et compte | 55,719 % | 0,245604 | 337 / 337 |
| Témoin creux | 55,681 % | 0,245588 | 432 / 448 |
| Témoin masque décalé | 55,703 % | 0,245613 | 390 / 397 |
| Sommet | 55,741 % | 0,245607 | 406 / 396 |

43 056 origines ajustées, chacune avec une lecture de mèche déclenchée ; 13 782 ont aussi un déclenchement encore non résolu en fin de fenêtre. La condition compare log(high/low) arrondi à 12 décimales entre trois bougies, puis lit seulement la suivante. Écart contre CUT +0,026 point, IC mensuel 95 % [−0,107 ; +0,157] ; contre masque décalé +0,038 [−0,071 ; +0,149] ; contre creux +0,060 [−0,038 ; +0,158]. Le gain de Brier le plus marqué appartient au témoin creux et n'est pas confirmatoire.

[Protocole préalable](PROTOCOL.md) · [métriques](metrics.json) · [code](../../../research/token_grammar/inkturnstile_h1.py). Python 3.12.16 / NumPy 2.3.5. Depuis la racine : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.inkturnstile_h1 sortie`. Vérifié : position de déclenchement, préfixes immuables, invariance à l'échelle et au futur. Replays exacts (2,38 et 2,05 s), JSON et prédictions privées. Aucun score de symbole, réserve 2022–26, ordres ou rentabilité.