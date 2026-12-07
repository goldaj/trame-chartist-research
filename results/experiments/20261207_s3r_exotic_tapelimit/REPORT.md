# H1-347 TAPELIMIT — date et budget restants

[Protocole](../../../research/s3r_exotic/PROTOCOL_347_TAPELIMIT.md) · [Code](../../../research/s3r_exotic/tapelimit_h1_347.py) · [Mesures](metrics.json)

**124,44 MiB** chargés, 67,56 restants. 22 dates TRAIN et 8 MONITOR, au plus 506 et 184 origines. Pour atteindre les portes, il faut qualifier **10 des 12** dates TRAIN encore non testées, et **2 des 5** MONITOR. Deux échecs TRAIN supplémentaires au maximum. Quatre refus de taille et une journée incomplète maintenus ; son ZIP est facturé au budget.

12 dates nouvelles à moyenne observée coûtent 51,49 MiB, 57,77 à la médiane, 72,62 au p90 (hors budget), 96 à 8 MiB chacune. Le seuil moyen est 5,63 MiB par date qualifiée ; projection conditionnelle, aucune garantie. Le calendrier permet encore de poursuivre au coût nominal. Une date au prochain lot (19 décembre), puis reprendre la revue des coûts et la porte de couverture ; revue à 160 au plus tard, limites 8/192 inchangées. Aucun réseau ni modèle dans cet audit, deux relectures identiques.
