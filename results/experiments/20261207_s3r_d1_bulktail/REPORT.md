# D1-211 — BULKTAIL : privilégier les gros mouvements ne bat pas TWIN

Les grands mouvements passés reçoivent plus de poids au seul apprentissage. Aucune variation future ne donne de poids à une journée de test, et toutes les dates gardent la même cible et les mêmes règles.

| Variante | Exactitude équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN gelé | 54,5206 % | 0,247736 | — |
| Plus de poids aux grands mouvements | 54,2409 % | 0,247746 | 37 |
| Poids uniformes | 54,0883 % | 0,247764 | 36 |
| Plus de poids aux petits mouvements | 54,0374 % | 0,247785 | 35 |

−0,280 point vs TWIN, IC95 % apparié [−0,932 ; +0,349]. Le candidat donne un point brut plus élevé que les deux ajustements de contrôle, mais l'intervalle de chacun recouvre zéro. TWIN seul reste devant et aucune précision horaire n'est déduite de ce résultat.

1 826 clôtures 2017–21 ; rangs ex æquo, unité de variation changée, témoin uniforme exact, remplacement des amplitudes et des directions de test. Double calcul identique. Protocole `e88addd979362d4422dc8a050fa91916a5e5d230`. Code `research/s3r_d1/bulktail_d1_211.py` ; `python -m research.s3r_d1.bulktail_d1_211 --out daily211`. [Métriques](metrics.json). Réserves intactes et aucun ordre.
