# H1 : les motifs qui se répètent d’une journée à l’autre ne battent pas CUT

Deux champs comparent la direction des pas horaires successifs entre deux fenêtres de 24 heures, dont un pondéré par le minimum de mouvement commun. La comparaison de même phase obtient **55,158 %**, contre **55,308 %** pour CUT sur les mêmes 17 520 heures. Elle ne modifie que 302 décisions, 138 corrections et 164 dégradations ; IC apparié mensuel [−0,369 ; +0,074] point.

| Version | 2020 | 2021 | Total |
|---|---:|---:|---:|
| CUT local | 56,830 % | 53,807 % | 55,308 % |
| Trois champs communs | 56,761 % | 53,404 % | 55,071 % |
| Deux retours antérieurs conventionnels | 56,801 % | 53,429 % | 55,103 % |
| Récurrence des pas à même phase | 56,776 % | 53,565 % | 55,158 % |
| Récurrence avec la journée ancienne tournée | 56,593 % | 53,521 % | 55,046 % |

La permutation modifie le token partout, mais le sens de la prédiction ne change que dans 224 cas par rapport à l’alignement exact. Écart de +0,113 point [−0,011 ; +0,243], donc on ne peut pas attribuer un gain à l’ordre. Le Brier aligné (0,246323) est aussi moins bon que CUT (0,246232). Les retours conventionnels gardent cinq champs et le même modèle, sans utiliser le même type d’information. Pas d’amélioration robuste ni de réutilisation comme victoire de marché.

[Protocole](PROTOCOL.md), [code de replay](check.py), [métriques](metrics.json). Deux fenêtres chronologiques closes jusqu’à t−2h, pas nul, inversion et invariance d’échelle vérifiés. Commande depuis les mêmes entrées gelées H1 : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python check.py`. Référence globale CUT 55,714 % sur 43 800 origines, séparée du lot local. Aucun résultat individuel ni réserve ouverte.
