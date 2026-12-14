# EUR/USD natif · Premier pilote sans gain confirmé

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json) · [Intégrité de la source](../20261214_world_eurusd_source_qualification/REPORT.md)

L’actif prédit est le bid **EUR/USD**, sans signal BTC ni fixing BCE. Les modèles sont ajustés sur le premier semestre 2020 et évalués sur le second, avec mêmes origines pour chaque bras. Les 60 doublons exacts du flux ne sont comptés qu’une fois et aucune séance manquante n’est sautée.

| Horizon | TRAIN / test | Rendements seuls | Retour strict | Corrigées / ajoutées | Borne basse strict − réf. | Retour simple |
|---|---:|---:|---:|---:|---:|---:|
| H+1 UTC | 1 801 / 1 406 | 51,513 % | 51,808 % | 20 / 16 | −0,010 pt | 50,808 % |
| Prochaine ancre ouvrée, 16 h NY | 106 / 114 | 46,402 % | 41,761 % | 1 / 6 | −8,696 pt | 46,875 % |

En H+1, 504 tokens stricts émis, seulement 36 changements directionnels. Gain ponctuel de 0,296 point contre la référence et Brier légèrement **moins bon** (0,249582 contre 0,249538). En D1, la constante fait 50 % et bat les trois modèles en BA. L’essai quotidien mélange 92 cibles du lendemain calendaire et 22 après fin de semaine ; le témoin de rendements y donne 43,713 % et 57,500 % respectivement, sans taille suffisante pour une conclusion par régime. Le strict dégrade les deux sous-lots.

Pas de promotion ni de comparaison directe aux références BTC. Rejouer avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py EURUSD-M1-2020.zip` et la source de l’intégrité ci-dessus. La suite utile est un millésime différent fixé à l’avance et, séparément, un bloc d’entraînement plus long, plutôt que réutiliser 2020 pour régler les seuils. Aucun prix ni prévision unitaire, aucun ordre ni réserve.
