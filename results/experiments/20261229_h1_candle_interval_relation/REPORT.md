# Transport H+1 des relations d'intervalles OHLC

29 décembre 2026 01 h 31. [Protocole préalable](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json), commit préalable `949ace4f9abd581853561f4234b94e2006364988`. 16/16 SHA256 vérifiés, 441 fixtures, préfixes contrôlés, deux sorties identiques octet pour octet. 16 évaluations, 8 721 heures TRAIN 2018 puis deux DEV de 1 425 heures.

| DEV 2019 | LAST | COUNT8 | RANGE | BODY | UNORIENTED | DISAGREE | LAG | JOINT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 54,965 % | 55,033 % | 54,965 % | 54,279 % | 54,965 % | 54,965 % | 54,965 % | 53,649 % |
| 2019NovDec | 56,995 % | 56,852 % | 56,995 % | 56,801 % | 56,995 % | 56,995 % | 56,995 % | 56,613 % |

| Bras | Août–septembre : réparées / nuisances, borne vs LAST (pp) | Novembre–décembre : idem |
|---|---:|---:|
| LAST | 0/0 ; 0,000 | 0/0 ; 0,000 |
| COUNT8 | 1/0 ; 0,000 | 0/2 ; -0,292 |
| RANGE | 0/0 ; 0,000 | 0/0 ; 0,000 |
| BODY | 94/112 ; -2,158 | 107/113 ; -1,749 |
| UNORIENTED | 0/0 ; 0,000 | 0/0 ; 0,000 |
| DISAGREE | 0/0 ; 0,000 | 0/0 ; 0,000 |
| LAG | 0/0 ; 0,000 | 0/0 ; 0,000 |
| JOINT | 91/112 ; -2,941 | 114/120 ; -1,901 |

**Conclusion.** RANGE, UNORIENTED, DISAGREE et LAG reproduisent exactement les 2 850 décisions de LAST, malgré 883/869 différences de codes plage/corps et 1 034/1 021 différences de plage contre retard. BODY provoque 206 puis 220 bascules, mais plus de nuisances que réparations ; JOINT 203 puis 234 bascules, également défavorables. Les 10 cellules plage et 42 produit effectivement observées dans TRAIN couvrent les deux DEV (zéro inédit). Ni rareté de cellules TEST ni défaut de causalité n'explique le résultat. Le score de COUNT8 change seulement une décision puis deux, comme dans la cohorte historique identique précédente. Aucune confirmation d'un gain géométrique H+1 ; ne pas multiplier les variantes de cette famille sur ces mêmes cohortes. Le négatif J+1 est cohérent avec ce transport.

Aucune nouvelle source ni prix redistribué ; réserve fermée, CUT non apparié descriptif uniquement. Deux replays, un thread CPU, aucune décision de marché.
