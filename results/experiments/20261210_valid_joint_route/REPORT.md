# VALID · Deux retours simultanés n’impliquent pas une route commune

Sur 43 800 fenêtres H+1, 7 850 admettent les deux retours au même instant, mais 208 n’ont jamais de route commune ; dans 7 autres la route commune apparaît plus tard. Sur 1 826 fenêtres J+1 : 701 coïncidences, 54 sans route commune et 5 où elle arrive plus tard. Sans exiger la simultanéité, 8 103 fenêtres H+1 et 740 J+1 voient les deux retours à un moment donné. Ces écarts montrent qu’il s’agit de découpages différents sur les vraies fenêtres, sans établir d’intérêt prédictif.

Rejouer : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/trame_parallel/valid_joint_route.py`. Deux sorties identiques ; aucun entraînement, aucune réserve.
