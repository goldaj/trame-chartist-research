# VALID — Une précision ponctuelle de 60 % ne suffirait pas à confirmer l’objectif

En utilisant la dispersion des références **CUT (55,714 %, 43 800 h)** et **TWIN (54,521 %, 1 826 j)** de 2017 à 2021, voici les scores ponctuels indicatifs qui laisseraient une borne à 60 % **si un nouveau candidat avait la même dispersion**. Les deux valeurs sont les résultats par blocs d’un mois et de trois mois, pas une fourchette de confiance.

| Durée du futur test (illustration) | H+1 mois / trimestre | J+1 mois / trimestre |
|---|---:|---:|
| 6 mois | 61,81 / 62,59 % | 66,13 / 65,32 % |
| 12 mois | 61,24 / 61,75 % | 64,17 / 63,44 % |
| 24 mois | 60,89 / 61,25 % | 63,00 / 62,40 % |
| 60 mois | 60,56 / 60,78 % | 61,84 / 61,47 % |

Calcul : soustraire à 60 % l'écart du 5e percentile des rééchantillonnages au score historique (10 000 tirages de blocs), contrôlé à durée comparable. L'incertitude observée sur la direction quotidienne est nettement plus grande que sur l'horaire. Les résultats « six mois » par trimestre ne tirent que deux blocs par simulation : les lire comme un ordre de grandeur. Les estimations supposent une dispersion future similaire, ne modélisent pas les régimes futurs, et ne justifient pas de choisir le bloc qui donne la borne la plus favorable. La validation devra figer à l’avance son horizon, la règle de blocs et son lot indépendant et recalculer la borne sur les décisions réelles du candidat. **La règle de 60 % n’est pas changée.** Aucun entraînement, aucune lecture de la réserve, intégrité des références vérifiée. Rejeu un fil `python check.py` depuis la racine des sorties épinglées. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
