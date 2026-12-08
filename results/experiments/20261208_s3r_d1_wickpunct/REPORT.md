# D1-613 WICKPUNCT — les mèches comme ponctuation

**Pas de gain de direction.** Les changements de mèche font des découpages différents, sans faire mieux que la coupe fixe ou les marges seules. Sur 1 826 jours communs (1 706 ajustés), 307 décisions changent contre TWIN, 144 gagnées et 163 perdues.

| Variante | Équilibrée | Brier | Champs |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Marges seules | 53,597 % | 0,247772 | 8 |
| Tranches de quatre | 53,478 % | 0,248094 | 15 |
| Mèches décalées | 53,300 % | 0,248415 | 15 |
| Ponctuation par les mèches | 53,368 % | 0,247437 | 15 |

Delta apparié vs TWIN −1,152 point, IC mensuel 95 % [−2,871 ; +0,569] points ; vs fixe −0,110 [−1,679 ; +1,507] ; vs décalage +0,068 [−1,592 ; +1,682]. Le décalage change 1 794 vecteurs et 273 décisions. Brier descriptif légèrement meilleur que TWIN, pas de test confirmatoire. Les durées ouvertes sont censurées et distinctes. Pas de score de prochain symbole.

[Protocole préalable](PROTOCOL.md) · [métriques](metrics.json) · [code](../../../research/token_grammar/wickpunct_d1.py). Python 3.12.16 / NumPy 2.3.5. Depuis la racine : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.wickpunct_d1 sortie`. Tests déterministes de deux coupes distinctes, préfixes immuables et mutation future passée ; deux replays de 0,69 et 0,66 s avec JSON et prédictions privées identiques. Réserve 2022–26 fermée, aucune décision de marché.