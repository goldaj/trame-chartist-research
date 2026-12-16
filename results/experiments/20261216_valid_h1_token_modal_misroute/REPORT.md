# VALID — Apprendre l’amplitude peut améliorer le token sans améliorer le sens

| Amplitude | Token exact 2020 | Token exact 2021 | Sens du token 2020 | Sens du token 2021 |
|---|---:|---:|---:|---:|
| Fréquence globale figée par direction | 18,288 % | 18,767 % | 56,982 % | 53,722 % |
| Fréquence globale mise à jour après clôture | 21,484 % | 17,637 % | 56,836 % | 53,556 % |
| Dernier token, compteurs figés | 23,151 % | 19,966 % | 56,335 % | 53,383 % |
| Dernier token, compteurs mis à jour après clôture | 23,037 % | 19,943 % | 56,132 % | 53,429 % |
| Direction marginale CUT (tous les bras) | n/a | n/a | 56,830 % | 53,807 % |

La variante globale mise à jour gagne **+3,20 points de token exact** en 2020, mais perd **−1,13 point** l’année suivante. La variante conditionnée au dernier token est presque inchangée par le retour de la vérité. Si on prend le sens de son token modal comme une direction, la variante conditionnelle en ligne apporte 210 corrections pour 269 nouvelles erreurs en 2020, 314 pour 346 en 2021. Même un oracle choisissant à chaque heure entre le sens du mode et la direction marginale atteint seulement **59,214 % / 57,385 %** sur ce bras (max de tous les bras 59,458 % / 57,385 %). Ce sont des plafonds à réponse connue, pas des prévisions.

La marginale est identique à CUT par construction et l’alphabet des amplitudes est fixé avant test. Le mode joint sert à estimer le token exact, pas à réécrire le sens. Chaque réponse observée modifie le compteur avant la prévision suivante seulement; une mutation intégrale des réponses 2021 ne change aucune émission jusqu'à sa première prévision. Cohortes 8 760 heures par année, un seul panel BTC, aucun accès à la réserve. `PYTHONPATH=. python check.py frozen_loader.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Scores](results.json).
