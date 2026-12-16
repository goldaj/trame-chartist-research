# VALID · Écarter les anciennes erreurs d’entraînement ne suffit pas à battre TWIN

| Précision directionnelle équilibrée | Avril–déc. 2020, 274 jours | 2021, 365 jours |
|---|---:|---:|
| TWIN | 54,35 % | 55,70 % |
| Nombre d’erreurs, compteur chargé avec TRAIN | 52,30 % | 54,73 % |
| Nombre, départ à froid en janvier 2020 | 52,53 % | 54,57 % |
| Ordre, compteur chargé avec TRAIN | 52,98 % | 54,04 % |
| Ordre, départ à froid en janvier 2020 | 50,42 % | 55,38 % |

Supprimer l’apprentissage antérieur à 2020 rend le mot ordonné **meilleur de 1,34 point en 2021**, mais **moins bon de 2,56 points** sur la fin 2020. À froid, il corrige 14 décisions et en dégrade 15 en 2021 ; le delta de BA face à TWIN est de −0,32 point et son intervalle mensuel va de −3,14 à +2,46 points. Il améliore la Brier brute 2021 par rapport à TWIN (**0,248561 contre 0,249911**, environ 0,54 % d’erreur en moins), sans améliorer les directions. Ce contrôle n’attribue donc pas l’échec du bras initial au seul historique de TRAIN.

Le repère TWIN lui-même reste inchangé. Les premières origines sans quatre réponses de 2020 reviennent au repère. Mutation des réponses et des mots après coupure contrôlée ; contrôle ajouté pour vérifier que le compteur démarré vide modifie effectivement des probabilités, après correction de son accumulateur numérique. Précontrôle UTC réussi ; aucune réserve ouverte.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Chiffres](results.json) · [Chargeur](../20261216_d1_token_cross_scale/frozen_loader.py), `PYTHONPATH=. python check.py frozen_loader.py` depuis les entrées qualifiées.
