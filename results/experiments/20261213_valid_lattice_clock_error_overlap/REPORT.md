# VALID · LATTICE : le changement d’heure détruit plus de décisions qu’il n’en répare

1 826 jours, mêmes dates, cibles, TWIN et seuils vérifiés bit à bit. Aucun fit ici : sorties gelées du modèle d'origine (fenêtre terminée une heure tôt) et du rejeu aux clôtures UTC. TWIN 54,521 %.

| Ensemble des décisions modifiées contre TWIN | Corrections | Dégradations |
|---|---:|---:|
| Commun au décalé et à l’UTC | 53 | 37 |
| Seulement en fenêtre décalée | 30 | 22 |
| Seulement en fenêtre UTC prévue | 48 | 84 |
| Total décalé | 83 | 59 |
| Total UTC | 101 | 121 |

L'UTC fait mieux sur **70** jours, moins bien sur **114**, parmi 184 décisions différentes. La précision équilibrée passe de **55,657 % à 53,208 %**, écart **−2,449 points** (IC95 % par blocs du mois d'origine [−4,086 ; −0,887]). Plus de corrections brutes avec UTC ne suffit pas : son nombre de dégâts double (59→121). À titre de contrôle, le bras **grille fixe** passe de 54,004 % à 54,021 %, 88 décisions changées et IC [−0,885 ; +1,000] point. Il ne valide pas l'ancien résultat et n'est pas une preuve indépendante.

Les deux chaînes partagent la recette d'ajustement, pas les coefficients, car l’horloge change les entrées TRAIN autant que MONITOR ; impossible d'attribuer le différentiel à la frontière seule. L'heure ancienne est plus tôt, donc il ne s'agit pas ici d'une bougie future, mais d'une convention non annoncée qui modifie fortement le résultat. Ne pas sélectionner entre les deux horloges sur ce lot.

[Protocole](PROTOCOL.md) · [Code](coverage.py) · [Rapport UTC](../20261210_s3r_d1_latticeutc/REPORT.md). Deux lectures identiques, aucun prix ou choix par origine publié, pas de réserve lue.
