# H1-690 REPAIREXTENSION — 447 erreurs supplémentaires réparables, pas de règle gagnante

[Protocole](PROTOCOL.md) gelé avant lecture (9be7e305d4f02511b73f33586994b39c0de2b1f7). Douze archives primaires alignées sur les mêmes 43 800 origines, labels exploratoires pré-2022, mêmes probabilités CUT et seuil. Les huit de [H1-681](../20261208_s3r_exotic_repairceiling/REPORT.md) sont exactement reproduites. Les quatre suivantes sont toutes ajoutées (aucun choix au score) : 682 extrêmes minutes, 683 échelle guidée par la veille, 686 pente commune, 689 retour sur réseau corps-mèches. Les quatre audits de source n'ont pas de candidat à intégrer.

| Nouveau candidat | Corrections de CUT | Hors union des huit anciens | Lui seul parmi les douze |
|---|---:|---:|---:|
| 682 | 741 | 311 | 268 |
| 683 | 567 | 141 | 107 |
| 686 | 271 | 27 | 8 |
| 689 | 226 | 25 | 12 |

Les quatre ajoutent **447** heures auparavant non réparables par les huit, sans double compte (union totale **1 818** au lieu de **1 371**). H1-682 apporte le plus de cas spécifiques et exploite des données minute, à la différence des trois autres : ce résultat ne suffit pas à attribuer l'écart à la seule résolution des extrêmes. Le plafond rétrospectif passe de **58,8497 % à 59,8735 %** ; c’est le score d’un sélecteur qui saurait déjà la bonne réponse, pas une prévision, ni une borne pour toutes les grammaires possibles. Selon l’année : 60,02 %, 62,64 %, 61,10 %, 59,37 %, 56,50 %. Le plafond tombe nettement selon la période : aucune conclusion tirée des années qui passent 60 %.

| Règle utilisable | Précision équilibrée | Corrections / dégradations vs CUT |
|---|---:|---:|
| CUT | 55,7143 % | 0 / 0 |
| Moyenne, 12 candidats et CUT | 55,6986 % | 211 / 220 |
| Les 4 nouveaux unanimes contre CUT + au moins un ancien d’accord | 55,7102 % | 29 / 31 |

La moyenne baisse descriptivement Brier (0,245577 vs 0,245642) mais ne bat pas CUT en direction. IC apparié par mois moyenne vs CUT : [−0,1129 ; +0,0856] point. Ni une majorité bricolée après coup ni l’oracle ne sont une validation. La diversification, en particulier par des données ou horloges réellement différentes, reste plus informative qu’une optimisation de seuil sur ces mêmes cas. [Empreintes et métriques](metrics.json), deux replays privés exacts en 1,05 s ensemble, aucun fit.

```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/repairextension_h1.py exotic690/a
```

Pas de réserve 2022–26, pas de prévision individuelle publiée ni d’intervention de marché.
