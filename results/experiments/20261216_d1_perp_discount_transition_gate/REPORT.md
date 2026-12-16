# J+1 — L’entrée en décote du perpétuel ne modifie qu’une prévision en 2021

| Direction équilibrée BTC | 2021 S1, 181 j | 2021 S2, 184 j |
|---|---:|---:|
| TWIN | 56,949 % | 54,477 % |
| Entrée en décote | 56,949 % | 55,038 % |
| Entrée la veille | 56,949 % | 54,477 % |
| Décote sans condition de transition | 56,949 % | 54,370 % |

Seulement quatre puis sept jours d’entrée sur 176 et 173 jours admissibles ; la version sans condition de transition est active 22 et 58 jours. L'unique changement de direction des 365 prévisions du candidat répare une erreur en second semestre. L'intervalle de l'écart vs TWIN inclut zéro [0 ; +1,648] point. Le témoin sans transition corrige six erreurs mais en ajoute six sur l’année. Le Brier du candidat ne s’améliore pas sur les deux lots. La source sélectionnée ne couvre que 2021 : elle ne permet pas de rejouer 2020.

Comparaison du mark et de l’index du même contrat, non deux prix indépendants ni signal de funding. Trois fenêtres à clôtures exactes, dernières informations à une heure ou plus de l’origine. Source et empreintes `research/s3r_exotic/perpdistance_h1_230.py` (SHA-256 `28652ebf5849fe8f49e7a174653b0a6356b942411c492eacf1242198605f1689`). Rejeu `PYTHONPATH=. python check.py pression.py racine_trame parent.py loader.py`, précontrôle UTC réussi. Aucun accès à la réserve.
