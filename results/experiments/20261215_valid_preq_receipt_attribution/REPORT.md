# VALID : sous retard, la perte de token exact change de cause selon la période

[Protocole](PROTOCOL.md) · [rejeu](check.js) · [métriques](metrics.json). Donner au script les métriques publiées du [stress H1](../20261215_h1_preq_token_receipt_stress/metrics.json) puis du [stress J1](../20261215_d1_preq_token_receipt_stress/metrics.json), vérifiées par empreinte Git.

| Grammaire/lot | Pénalité top-1 du complet, garde double | Part due au niveau du figé | Part due au changement du gain d’adaptation |
|---|---:|---:|---:|
| H1 Mouvement 2018–19 | −3,89 pts | −1,29 | −2,60 |
| H1 Mouvement 2020–21 | −0,30 pt | −0,43 | +0,13 |
| J1 Intervalles 2018–19 | −4,11 pts | +0,68 | −4,79 |
| J1 Intervalles 2020–21 | −2,33 pts | −2,33 | 0,00 |

Les pénalités anciennes viennent majoritairement de la disparition du gain d’apprentissage sur le token exact, mais ce n’est plus le cas dans les fenêtres récentes. Retarder les mises à jour seules change très peu le top-1. En J1 récent, la garde double **dégrade** le top-1 de 2,33 points tout en **améliorant** légèrement la log-loss totale (−0,00179) : l’amélioration d’amplitude conditionnelle (−0,00402) masque une perte sur la probabilité du signe (+0,00223). H1 ancien voit au contraire la perte totale se dégrader, surtout côté signe (+0,00570 contre +0,00285 d’amplitude).

Il s’agit d’une attribution arithmétique sur agrégats, pas d’un nouvel intervalle statistique ni d’une comparaison contrôlée de l’effet d’horizon. L’heure de garde est simulée et ne mesure pas un retard en production. Prochain pas logique : enregistrer la réception de chaque entrée avant de comparer nominal et réel ; conserver le modèle figé à la même horloge pour ne pas lui attribuer un avantage de contexte. Réserve fermée.
