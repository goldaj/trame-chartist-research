# VALID : combien de prévisions faut-il changer pour passer de CUT/TWIN à 60 % ?

Un routeur reste libre **à chaque origine**. Ce bilan n'impose ni mois ni durée de maintien. Chaque modification est une réparation ou un dommage ; un cas dans la classe minoritaire pèse davantage dans le score équilibré.

| Part imposée de dommages parmi les changements | H+1, 43 800 origines | J+1, 1 826 origines |
|---|---:|---:|
| 0 % | **1 825** (4,17 %) | **93** (5,09 %) |
| Au moins 10 %, arrondi entier | 2 267–2 283 (5,18–5,21 %) | 115–117 (6,30–6,41 %) |
| Au moins 25 %, arrondi entier | 3 555–3 651 (8,12–8,34 %) | 175–187 (9,58–10,24 %) |
| Au moins 50 % | Impossible même avec allocation favorable | Impossible même avec allocation favorable |

Dans chaque colonne, le premier seuil suppose des réparations de poids maximal et des dommages de poids minimal ; le second teste des dommages de poids maximal, en gardant les réparations idéales. Ce ne sont **pas** des garanties de réussite avec autant de changements : les marges ne disent pas où trouver ces cas ni comment les détecter avant la réponse. Les pourcentages désignent la charge par origine, pas la fréquence de changement entre deux experts qui donnent parfois le même vote.

La reconstitution est unique à permutation des étiquettes : à H+1, le menu peut réparer **65,42 %** des erreurs de la classe numériquement minoritaire contre **95,38 %** de l’autre ; à J+1, **95,14 %** contre **95,27 %**. Si les réparations étaient toutes parfaites dans une seule classe, les plafonds minoritaire/majoritaire seraient 70,231/76,788 % H+1 et 74,271/78,071 % J+1. Ce sont des budgets avec réponses, pas des signaux vivants. Ne pas attribuer les classes à hausse/baisse sans preuve indépendante.

Reproduction : `node budget.cjs ../20261214_valid_oracle_verified_native_491/metrics.json`, blob vérifié avant calcul. Aucune évaluation supplémentaire, aucun fit, aucun accès à la réserve 2022–26.
