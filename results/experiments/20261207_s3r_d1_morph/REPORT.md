# D1-199 — MORPH : les enveloppes n'améliorent pas TWIN

Une forte hausse ou baisse récente peut masquer les mouvements plus petits. MORPH construit des enveloppes de quatre heures et fait décroître l'influence d'un point avec son âge. Le token contient six ratios d'excès au-dessus et au-dessous, sur trois tiers de journée. La journée est entièrement close avant de déterminer l'amplitude servant à la pénalité.

| Variante | Exactitude équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN gelé | 54,5206 % | 0,247736 | — |
| MORPH | 54,4781 % | 0,247737 | 5 |
| Enveloppe non pénalisée | 54,4188 % | 0,247742 | 10 |
| Retours en ordre inverse | 54,4273 % | 0,247735 | 4 |

Écart MORPH−TWIN : −0,042 point, IC95 % apparié [−0,262 ; +0,180] point. Une année sur cinq devant TWIN ; masse équilibrée de changements 0,263 %. Trop peu pour justifier une nouvelle version. Pénalité et témoins coûtent le même nombre de champs.

1 826 clôtures 2017–21 ; fixture plate, pics déplacés, changement d'échelle, futur et trou ; 2 exécutions identiques, pas de nouveau téléchargement ni de réserve. Protocole `90c34606976436ed7c6c3333fa509ed98f25ae73`. Code `research/s3r_d1/morph_d1_199.py`. Commande `python -m research.s3r_d1.morph_d1_199 --out daily199`. [Métriques](metrics.json).
