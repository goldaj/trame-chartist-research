# H1-444 · MARGINLEDGER : mieux chiffrer la confiance, sans mieux choisir le sens

Audit sans ajustement des cinq derniers essais H1 avec prévisions (437, 438, 440, 442, 443), sur 43 800 origines appariées. Les changements du score de Brier sont donnés en millionièmes de point de score brut ; une baisse est favorable.

| Bras d’origine | Direction H+1 | Delta Brier total | Dû aux changements de confiance seuls | Dû aux décisions inversées |
|---|---:|---:|---:|---:|
| DAYVOICES | 55,734 % | −24,70 | −24,24 | −0,46 |
| SIGNGATE | 55,305 % | +348,71 | +264,24 | +84,47 |
| EDITGRAMMAR | 55,633 % | −67,35 | −71,99 | +4,63 |
| SPANCLAUSE | 55,577 % | −45,74 | −53,01 | +7,28 |
| PRINTSIZE | 55,630 % | −13,26 | −15,93 | +2,67 |

Chez trois candidats, le Brier baisse malgré un recul en direction : les changements de confiance sans bascule expliquent toute la baisse et compensent la dégradation sur les cas inversés. Le Brier d’EDITGRAMMAR baisse de −67,35 millionièmes (IC descriptif par mois [−106,62 ; −30,22]) ; si on conserve seulement les corrections sans bascule, −71,99, avec la direction de CUT exactement préservée par construction. DAYVOICES ne modifie que 230 décisions, toutes à moins d’un point de probabilité du seuil ; il répare 119 erreurs et en dégrade 111, sans preuve indépendante. Ce diagnostic ne transforme pas un gain de calibration en gain directionnel et ne sert pas à sélectionner une stratégie.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/marginledger_h1.py), [agrégats et empreintes](metrics.json). Deux répliques identiques ; reconstitution additive, seuil strict et égalités contrôlés. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/marginledger_h1.py`. Aucune sortie individuelle publiée, réserve fermée.
