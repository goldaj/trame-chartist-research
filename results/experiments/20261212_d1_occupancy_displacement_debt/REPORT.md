# J+1 · Un prix qui change de côté avant le vote des heures

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](METRICS.json). Au cours du jour clos, une première contradiction apparaît lorsque la clôture horaire se situe d’un côté de la clôture quotidienne précédente alors qu’au moins six heures nettes ont voté de l’autre. Deux exemples fictifs avec le même dernier signe et le même histogramme donnent deux mots différents. La mise à l’échelle et la coupure du futur ne changent pas les mots précédents.

Sur **1 826 jours** appariés (correcteur : 1 785 jours d’entraînement), **711** premières fermetures étaient observées contre **1 246** après inversion des 23 premières heures. L’inversion préserve la longueur du jour, le vote final et le dernier signe, **pas** la fréquence de l’événement. Les deux bras donnent 62 décisions différentes.

| Variante | Précision équilibrée | Corrections / nouvelles erreurs vs TWIN |
|---|---:|---:|
| TWIN | 54,521 % | — |
| Signe de clôture et occupation totale | 54,571 % | 19 / 19 |
| Première contradiction | 54,181 % | 23 / 30 |
| Même règle, intérieur inversé | 54,368 % | 30 / 33 |

Première contradiction contre TWIN : **−0,339 point** [−1,083 ; +0,383] (IC 95 % par mois) ; contre intérieur inversé [−1,132 ; +0,642]. Le découpage produit une différence observable mais n'améliore pas la direction dans cet essai. Rien n'est promu et le registre canonique n'est pas modifié dans ce cycle.

Rejeu : `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py`. Précontrôle UTC, empreinte et préfixe réussis ; réserve fermée, aucune donnée par cas publiée.
