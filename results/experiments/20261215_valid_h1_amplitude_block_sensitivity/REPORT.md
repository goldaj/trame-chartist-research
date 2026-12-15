# VALID H+1 — Le gain d’amplitude tient à plusieurs échelles, mais s’essouffle en fin de fenêtre

Comparaison appariée inchangée : gain de Brier marginal de la fréquence contextuelle sur la fréquence sans contexte, sans utiliser le sens. Gain moyen **0,00873 et 0,00411** ; les intervalles sont tous au-dessus de zéro sur les deux lots.

| Taille des blocs UTC | IC 2018–19 | IC 2020–21 |
|---|---:|---:|
| Semaine (105 blocs) | [0,00607 ; 0,01182] | [0,00277 ; 0,00557] |
| Mois (24 blocs) | [0,00549 ; 0,01247] | [0,00202 ; 0,00645] |
| Trimestre (8 blocs) | [0,00493 ; 0,01283] | [0,00211 ; 0,00610] |

Le gain central reste positif après retrait de n'importe lequel des huit trimestres de chaque lot. Les **deux derniers trimestres de 2021** n’ajoutent cependant que **0,000397 et 0,000067** au score, en valeur centrale, nettement sous la moyenne. Ce point appelle une vérification de transfert, pas un réglage sur ces derniers mois. Le bootstrap à huit blocs est peu résolu ; ce test ne fabrique pas un nouveau lot hors échantillon et ne conclut ni à un gain de sens ni à un seuil de déploiement. Réserve fermée. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
