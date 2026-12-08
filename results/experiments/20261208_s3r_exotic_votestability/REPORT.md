# H1-710 VOTESTABILITY — audit du vote majoritaire sans sélection

**Le vote à 55,749 % contre 55,714 % CUT est reproduit exactement, mais son avantage n'est pas établi.** Sur 43 800 origines, +0,035 point ; IC mensuel 95 % [−0,039 ; +0,112]. Le vote change 329 directions, dont 173 corrections et 156 dégradations ; le Brier est presque identique (0,245640 contre 0,245642).

| Classe vraie | Corrections | Dégradations | Contribution à l'écart de précision équilibrée |
|---|---:|---:|---:|
| Hausse | 96 | 59 | +0,082 point |
| Non-hausse | 77 | 97 | −0,047 point |
| Total | 173 | 156 | +0,035 point |

| Année | Écart vote − CUT, points | Écart sans l'année, points |
|---|---:|---:|
| 2017 | −0,038 | +0,048 |
| 2018 | +0,046 | +0,031 |
| 2019 | +0,130 | +0,011 |
| 2020 | +0,017 | +0,040 |
| 2021 | −0,003 | +0,045 |

Avec le seuil maintenu à quatre, retirer un seul candidat modifie entre 80 et 228 décisions du vote. Les écarts contre CUT vont de +0,005 à +0,035 point, descriptifs, sans promotion du meilleur sous-ensemble. Le gain nominal est plus marqué en 2019 et améliore surtout la détection des hausses. L'intervalle de confiance inclut zéro ; l'exclusion d'années ne convertit pas une exploration en validation.

[Protocole préalable](PROTOCOL.md) · [métriques](metrics.json) · [code](../../../research/token_grammar/votestability_h1.py). Python 3.12.16 / NumPy 2.3.5. Depuis la racine disposant des archives : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.votestability_h1 sortie`. Vérifié : alignement dates, cibles, prévalences et CUT, vote identique à H1-708, contributions reconstituées. Deux JSON exacts, 0,38 et 0,23 s. Pas de nouvel ajustement, réserve 2022–26 fermée, aucun ordre, aucun PnL.