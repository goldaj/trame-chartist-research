# VALID · Premier backtest DVOL : aucune amélioration de direction

Gel public-reproductible par empreinte, avec délai conservateur d’un jour après la clôture DVOL (réception historique non attestée). Ajustement avril–juin 2021 ; évaluation figée octobre–novembre 2021. Aucun apprentissage sur les deux mois test.

| Précision directionnelle équilibrée | H+1, 1 367 heures | J+1, 56 jours |
|---|---:|---:|
| CUT / TWIN local | **56,29 %** | **57,14 %** |
| Décalage de probabilité sans donnée externe | 55,53 % | 50,00 % |
| Volatilité réalisée BTC seule | 55,54 % | 50,00 % |
| Variation DVOL seule | 55,24 % | 50,00 % |
| Réalisée + DVOL | 54,94 % | 50,00 % |
| Fusion avec DVOL vieilli d’un jour de plus | 55,10 % | 50,00 % |

**H+1 :** la fusion corrige 68 erreurs et en crée 83. Seules **deux** corrections ne sont pas déjà apportées par la volatilité réalisée seule ou par la version retardée. L’IC apparié par semaines du delta contre CUT va de **−2,57 à +0,21 points**. La Brier baisse de 0,247216 à 0,246400, mais le bras sans donnée externe est déjà à 0,246461 ; le gain marginal attribuable à la fusion est petit.

**J+1 :** tous les bras recalibrés prédisent **zéro hausse sur 56 jours**, contre 30 pour TWIN et 28 observées. Le biais existe déjà avec l’intercept seul : ce pilote ne permet donc pas d’isoler un effet de DVOL sur la décision quotidienne. Le plafond de 80,36 % que donnent rétrospectivement ces 13 réparations appartient à un comparateur toujours baissier ; il est **dégénéré**, exclu du menu d’oracle crédible. La fusion n’ajoute aucune réparation au témoin.

La couverture partielle, la seule période de test et l’absence de preuves de première réception rendent ces scores exploratoires. Les mutations des réponses test ne changent aucune sortie ; précontrôle UTC réussi. Prochaine étape utile, sans réoptimiser ce lot : étendre les mois éligibles et tester un recalibrage qui ne transforme pas le repère J+1 en prévision à classe unique. Réserve fermée.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Chiffres](results.json) · [Chargeur](../20261216_d1_token_cross_scale/frozen_loader.py), `PYTHONPATH=. python check.py frozen_loader.py panel_dvol.json`.
