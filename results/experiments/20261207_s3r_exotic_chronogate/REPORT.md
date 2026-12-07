# H1-378 CHRONOGATE — apprendre le temps entre les mots

[Protocole](../../../research/s3r_exotic/PROTOCOL_378_CHRONOGATE.md) · [Code](../../../research/token_grammar/chronogate_h1.py) · [Mesures](metrics.json)

| Découpage | Temps conventionnel | Âges réellement observés |
|---|---:|---:|
| Fixe 6 h | 52,365 % | 52,282 % |
| Adaptatif | 52,780 % | 52,986 % |

Sur 43 800 origines, CUT reste à **55,714 %** ; l'adaptatif à temps réel recule de −2,728 points face à CUT (IC95 de −3,366 à −2,069) en changeant 14 948 décisions. Il dépasse le fixe à temps réel de **+0,705 point** (borne corrigée **+0,151**) : c'est un contraste entre architectures appariées, pas une amélioration absolue. Comparé à l'adaptatif à âges conventionnels, +0,206 point (borne corrigée −0,050), donc l'intérêt marginal des âges réels n'est pas établi. Le contraste factoriel descriptif vaut +0,290 point (intervalle par mois +0,098 à +0,500). Ce résultat est exploratoire sur 2017–21 ; pas de promotion.

Gradients vérifiés numériquement. Deux relectures CPU identiques, graines agrégées à budget identique. Ce réseau apprend embeddings, décroissance et sortie mais pas le découpage et ne lit que trois symboles. Réserve fermée. Commande : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.chronogate_h1 --out out/h1-378`.
