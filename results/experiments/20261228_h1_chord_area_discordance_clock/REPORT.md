# H+1 — horloge d'aire relative à la corde : pas de transfert

[Protocole avant score](https://github.com/goldaj/trame-chartist-research/blob/247bebe5d1023ead43a5642512b8e6325e372e6a/results/experiments/20261228_h1_chord_area_discordance_clock/PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json)

20 évaluations, 16 SHA natifs vérifiés, 8 740 TRAIN 2018 et deux lots de 1 444 origines 2019. 15 625 fixtures, 468 750 contrôles préfixe/réflexion/échelle + 93 750 renversements, 15 564 mots à frontières DYN/REVERSE distinctes, 2 549 durées retardées exactes. L'identité de première clôture strictement déclenchée n≥4 a été assertée sur toutes les ouvertures de segments concernées, sans exception.

| Bras | Août–septembre BA | Nov.–déc. BA | Bascules vs LAST (2 lots) | Réponses nettes (2 lots) |
|---|---:|---:|---:|---:|
| LAST | 55,058 % | 56,932 % | 0/0 | 0/0 |
| AGE | 55,058 % | 56,932 % | 0/0 | 0/0 |
| LENGTH | 55,058 % | 56,932 % | 0/0 | 0/0 |
| EMIT | 55,058 % | 56,932 % | 0/0 | 0/0 |
| DYN | 54,366 % | 56,894 % | 27/50 | -9/0 |
| REVERSE | 54,495 % | 56,354 % | 31/32 | -7/-8 |
| UNIT | 54,550 % | 57,192 % | 9/22 | -7/4 |
| FIX4 | 55,058 % | 56,932 % | 0/0 | 0/0 |
| CLOCK-LAG | 54,336 % | 56,354 % | 81/74 | -9/-8 |
| TOKEN-LAG | 54,490 % | 56,748 % | 33/60 | -7/-2 |

DYN produit 308/314 fermetures (252/267 déclenchements), REVERSE 335/333 (308/304), UNIT 254/245 (164/158). DYN et REVERSE diffèrent sur 1 435/1 440 tokens ; DYN et UNIT sur 1 220/1 243 ; DYN et CLOCK-LAG sur 879/890. Pourtant DYN perd neuf bonnes réponses nettes dans le premier lot et a exactement le même nombre de bonnes réponses que LAST dans le second, avec 50 bascules et BA légèrement moindre. AGE/LENGTH/EMIT/FIX4 reproduisent LAST sur les deux lots. L'effet du signe seul UNIT est local (57,192 % contre 56,932 %, +4 nettes, borne −0,078 point au second lot ; −7 nettes au premier). Aucun effet attribuable ni transporté.

Ne pas retuner. `python run.py Q1Q2 Q3 Q4 mois2019`. Cible identique, données bornées, aucun prix, poids, prévision individuelle ou réserve. Pas de nouveau CUT apparié.
