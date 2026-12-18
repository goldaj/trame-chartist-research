# TRAME : contrôler ensemble les variantes des deux banques BTC

Sur les banques gelées, **aucune des quatorze variantes** ne bat la référence de son horizon, même en écart ponctuel. Les échantillons, les labels, le seuil de décision et les modèles sont inchangés. L'exercice estime surtout le coût d'une comparaison multiple sur un échantillon commun.

| Horizon | Référence | Meilleure variante du panel (exploratoire) | Écart vs référence | Borne inférieure 95 % individuelle | Borne inférieure 95 % simultanée |
|---|---:|---|---:|---:|---:|
| H+1, 17 520 heures | CUT 55,308 % | whole, 55,051 % | −0,257 pt | −0,426 pt | −1,021 pt |
| J+1, 731 jours | TWIN 56,317 % | delayed, 56,271 % | −0,046 pt | −1,724 pt | −3,342 pt |

Le quantile de correction simultanée vaut 0,765 point à H+1 et 3,296 points à J+1. Rééchantillonnage apparié par jour à H+1 et par semaine à J+1, 3 000 tirages communs par horizon. « delayed » est le champ de la banque quotidienne, pas une nouvelle règle. Il corrige 31 décisions et en dégrade 30 mais reste légèrement derrière sur la moyenne des deux sensibilités (balanced accuracy). Les scores individuels et leurs écarts, pour les 14 variantes, sont dans [metrics.json](metrics.json).

Ces bornes ne portent que sur la famille annoncée dans le protocole. Elles ne corrigent pas les centaines de recherches passées sur MONITOR, ne démontrent pas que des gains sont impossibles, et ne valent pas validation indépendante. Pour promouvoir une future règle, garder un protocole de confirmation préspécifié sur une période non utilisée pour la sélectionner. Aucune promotion ni accès à la réserve 2022–2026.

Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py chemin/exotic115/private_predictions.npz chemin/daily39/private_predictions.npz` (Python 3.12.16, NumPy 2.3.5). Les deux banques sont vérifiées par hash dans le script ; le premier essai s'est arrêté à la conversion JSON du compteur NumPy, corrigée sans modifier le calcul.
