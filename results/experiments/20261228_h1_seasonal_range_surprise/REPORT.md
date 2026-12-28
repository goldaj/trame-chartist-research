# H+1 — Surprise de portée saisonnière

Sept fits sur 8 735 origines TRAIN 2018, deux fenêtres DEV de 1 439 heures chacune. Les 16 empreintes des archives natives BTC/USD Bitstamp sont vérifiées ; aucun téléchargement ni donnée après 2019. 48 contrôles synthétiques d'échelle et décalage. Deux exécutions identiques octet pour octet, SHA-256 des métriques locales `832dd6b00fc0189b9c9bb1945e863f945d7c2aa6b8e31bd7d9e6e450f60ed13c`. [Protocole antérieur](PROTOCOL.md), [code](run.py), [agrégats](metrics.json).

| Bras | BA août-sept. | BA nov.-déc. | NLL équilibrée août-sept. | NLL nov.-déc. | changements vs LAST |
|---|---:|---:|---:|---:|---:|
| LAST | 55,046 | 56,924 | 0.688327 | 0.683626 | 0/0 |
| POOLED | 55,046 | 56,924 | 0.688363 | 0.683707 | 0/0 |
| SEASONAL | 55,046 | 56,924 | 0.688167 | 0.683598 | 0/0 |
| SHIFT12 | 55,046 | 56,924 | 0.688047 | 0.683521 | 0/0 |
| LAG24 | 55,046 | 56,924 | 0.688494 | 0.683834 | 0/0 |
| LOCAL24 | 55,046 | 56,924 | 0.688269 | 0.683959 | 0/0 |
| HOUR | 54,855 | 56,328 | 0.688748 | 0.686879 | 34/33 |

La comparaison saisonnière produit effectivement des tokens différents du seuil global (77, puis 60), de la phase opposée (110, puis 87), du retard de 24 h (542, puis 466) et du seuil mobile (337, puis 407). **Pourtant les cinq variantes de portée retournent exactement les mêmes directions que LAST sur les 2 878 cas.** La légère amélioration de NLL saisonnière face à LAST est inférieure à celle du témoin de phase opposée dans les deux fenêtres. La catégorie horaire brute modifie 34 puis 33 décisions, avec 15 réparations contre 19 dégradations puis 12 contre 21 ; borne de gain BA −0,853 et −1,202 point. Pas de preuve d'une information saisonnière directionnelle, et ne pas traiter l'heure opposée comme test indépendant.

Limites : médianes de TRAIN figées, cohortes DEV déjà utilisées, horaires de clôture UTC supposés disponibles, pas de latence historique attestée ; pas de vecteur CUT apparié. Données Bitstamp utilisées pour recherche personnelle non commerciale, aucune donnée brute, seuil ajusté, probabilités par origine ou poids publiés. Aucun gain ni promotion ; réserve 2022–26 fermée.
