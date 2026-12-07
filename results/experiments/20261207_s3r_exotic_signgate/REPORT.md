# H1-438 · SIGNGATE : le volume explique l’essentiel du gain sur la lettre

Deux lettres horaires passées aident à prédire la lettre suivante. Mais en séparant les trois composantes, le gain du suffixe conjoint est de 0,0610 bit sur le volume conditionnel et de 0,0048 bit sur le signe ; le type de prix conditionnel perd 0,0050 bit par rapport à l’unigramme. Ce n'est pas un gain équivalent sur la direction.

| Bras | Lettre exacte | Bits signe ↓ | Bits type sachant signe ↓ | Bits volume sachant type ↓ | Direction équilibrée |
|---|---:|---:|---:|---:|---:|
| Unigramme / repère CUT | 16,53 % | 0,99960 | 1,01022 | 0,95916 | 55,714 % |
| Suffixe conjoint | 20,18 % | 0,99478 | 1,01526 | 0,89815 | 55,259 % |
| Signe isolé, suffixe récent | 20,30 % | 0,99287 | 1,01526 | 0,89815 | 55,305 % |
| Signe isolé, suffixe ancien | 19,73 % | 0,99977 | 1,01526 | 0,89815 | 55,607 % |

Décoder le signe à part améliore légèrement sa perte propre sur la lettre, sans améliorer la décision finale à H+1. Sur 43 800 origines (43 056 avec ajustement), le signe isolé perd 0,409 point de précision équilibrée contre CUT (IC apparié par mois [−0,713 ; −0,132]), Brier 0,245991 contre 0,245642 ; son +0,046 point contre le suffixe conjoint n’est pas établi. Le signal auxiliaire de volume est réel sur ce lot au sens descriptif, pas une preuve indépendante ni un signal de direction. La comparaison de la première ligne associe deux témoins distincts : unigramme pour la lettre et CUT pour la cible.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/signgate_h1.py), [agrégats](metrics.json). Deux répliques identiques octet pour octet, contrôle de causalité et collision. Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/signgate_h1.py exotic438/a`. Dépendances locales exactes indiquées par JOINTLETTER et TRISCOPE ; empreintes des données, du repère et du script dans les agrégats. Ni détails par origine ni réserve ouverts.
