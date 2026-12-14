# VALID : l’ordre récent des désaccords ne révèle pas les bonnes corrections

Les **10 experts** ont été choisis sans labels par couverture des masques TRAIN. Les modèles peuvent changer à chaque origine ; mêmes 26 273 heures / 1 095 jours de MONITOR, mêmes poids clairs, aucun réglage après coup.

| Entrée du sélecteur | H+1 | J+1 |
|---|---:|---:|
| CUT/TWIN | 55,969 % | 55,062 % |
| Désaccord actuel seul, côté et marge du repère | 55,722 % | **55,403 %** |
| + résumés des six motifs antérieurs sans ordre | 55,704 % | 53,565 % |
| + ordre réel | 55,703 % | 54,325 % |
| + ordre permuté à contenu identique | 55,815 % | 54,424 % |

Le bras simple quotidien ne change que **12 décisions : 8 réparations et 4 dommages**, soit +0,341 point mais intervalle [−0,219 ; +0,934] point. L’ordre réel n'améliore pas ce bras ; le témoin permuté a même un chiffre légèrement supérieur. Les scores de risque sur dates de désaccord ne donnent pas d’avantage robuste à l’ordre (Brier J+1 du signal réel : 0,24862, contre 0,24788 sans historique). Ne pas choisir un ordre ou un horizon parmi ceux-ci après observation.

Le test de permutation conserve moyenne et écart type ; six heures retirées en raison d'une fenêtre discontinue. Les seuils natifs, IDs et empreintes d'entrée sont figés, [résultats agrégés](metrics.json). Rejeu `python replay.py RACINE REGISTRE.json CARTE_NATIFS.json`, même [menu compact](../20261214_valid_frozen_oracle_coverage_curve/REPORT.md). Aucun accès à la réserve ni export unitaire.
