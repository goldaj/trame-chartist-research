# D1-77 · CIRCULATION

**Le sens des boucles d'états n'aide pas la prévision D1.** Les transitions entre baisses et hausses, faibles et fortes, résumées par trois cycles orientés, donnent **54,02 % contre 54,52 %** pour TWIN (−0,50 point, IC apparié mensuel 95 % [−1,31 ; +0,24]). Ce candidat ne bat pas le comptage des mêmes transitions sans leur sens.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| TWIN seul | 54,52 % | 0,247736 |
| TWIN + cycles orientés | 54,02 % | 0,247728 |
| TWIN + cycles avec liaison artificielle fin→début | 54,03 % | 0,247730 |
| TWIN + transitions non orientées | 54,33 % | 0,247771 |
| TWIN + cycles sur ordre permuté | 53,61 % | 0,247791 |

Deux parcours aux mêmes états et fréquences, mais de circulation opposée, sont séparés par la fixture. La fermeture artificielle change le token sur **1 381 jours** pour la fenêtre de 24 h et **1 369** pour celle de 72 h, mais ne change guère ses performances. Cela écarte l'idée que la simple ouverture du chemin masquait un gain dans cette variante. Les six champs ont un rang effectif six dans le premier TRAIN. L'écart Brier face à TWIN est ponctuel et non testé ; pas de promotion.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_77_CIRCULATION.md) · [Code](../../../research/s3r_d1/circulation.py) · [Agrégats](metrics.json). Fixtures ordre, silence, causalité et échelle passées ; TWIN au bit près et replay exact. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.circulation --out daily77`. Aucun prix ou résultat par jour publié et réserves intactes.
