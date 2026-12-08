# H1-508 MOTIFBAND
Exploration H+1 pré-2022, [protocole gelé](PROTOCOL.md) avant calcul (e459b0f). Un petit arbre non bayésien choisit une coupure de contextes entre quatre ratios de bougies. 43 800 origines, dont 43 056 avec correction éligible. 58 des 59 mois ajustables sélectionnent le ratio directionnel du corps, aucun ne retient les mèches, la concentration du range ou la position terminale ; un mois revient à l'intercept. La taille effective est donc inférieure au vocabulaire proposé.

| Décodeur | Exactitude équilibrée | Brier |
|---|---:|---:|
| Arbre | 55,625 % | 0,245572 |
| Arbre, token retardé de 24 h | 55,679 % | 0,245623 |
| Ridge, même token | 55,701 % | 0,245609 |
| Intercept seul | 55,681 % | 0,245608 |
| CUT | 55,714 % | 0,245642 |

708 corrections et 716 dégradations contre CUT. Écart −0,089 point, IC mensuel apparié 95 % [−0,255 ; +0,089] ; tous les contrastes directionnels recoupent zéro. Brier descriptivement meilleur, pas d'avantage de direction ni d'attribution propre à la coupure. Comparaison directe à CUT, non au panel G1/G2/CX96 sur d'autres cohortes. Objectif 60 % non atteint, aucune inférence financière.

[Code](../../../research/token_grammar/motifband_h1.py), [agrégats et empreintes](metrics.json). Fixtures (seuil connu, collision et causalité) puis deux exécutions CPU, fichiers agrégés et archives locales identiques octet pour octet. Prévisions par origine et données privées non diffusées.
```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.motifband_h1 exotic508/a
```
