# J+1 : la dispersion du jour n’améliore pas l’amplitude suivante de façon reproductible

| Brier ordonné marginal (plus bas = mieux) | 2018–19 (730 jours) | 2020–21 (731 jours) |
|---|---:|---:|
| Fréquence 90 jours | 0,19725 | 0,19007 |
| Dispersion des 24 rendements H1, actualisée après chaque réponse | 0,19436 | 0,19118 |
| Même dispersion, table figée | 0,19811 | 0,19028 |
| Plus grand mouvement horaire, actualisé | 0,19458 | 0,19146 |
| Mouvement quotidien absolu, actualisé | 0,19675 | 0,19178 |
| Dispersion H1 retardée de 7 jours, actualisée | 0,19305 | 0,18855 |

Écart principal (score du témoin moins candidat) +0,00289 [−0,00107 ; +0,00811] puis −0,00111 [−0,00232 ; +0,00007] ; la log-loss se dégrade sur les deux lots. Le témoin à sept jours fait même mieux que la dispersion fraîche sur les deux lots, sans être démontré meilleur que la fréquence simple sur les deux lots. Sur ces fenêtres, le test n’isole pas d’avantage à connaître la dispersion intra-journalière la plus récente, même sous la boucle noter puis apprendre. Contrairement au pilote conditionné par sens, la fréquence de comparaison ne filtre pas selon le sens ni l’état intrajournalier. Sens inchangé (TWIN 51,32 % / 56,32 % sur ces lots seulement).

Couverture complète ; vérification par troncature (aucune clôture après l’origine) sur une origine sur 23. Pas de lecture de la réserve. Rejouer depuis la racine des données TRAME : `flock -n ../d1-cycle.lock env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python check.py base.py` ; base épinglée et empreintes vérifiées par le script. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
