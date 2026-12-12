# H+1 : les boucles longues n’ont pas assez de couverture pour atteindre 60 %

[Protocole](PROTOCOL.md) · [Code](check.py) · [Parseur source](../20261212_h1_loop_erased_orientation/check.py). Rejeu chez Bitstamp, même repère CUT **55,964 %** sur **26 279 heures** historiques. Les émissions du parseur ont toutes été reproduites. Parmi 1 033 boucles orientées, 600 ont quatre gestes et 433 au moins six.

| Occasions d'intervention | Heures | Erreurs réparables (hausses / non-hausses) | Plafond a posteriori |
|---|---:|---:|---:|
| Longueur ≥6 | 433 | 88 / 93 | 56,654 % |
| Toute orientation non nulle | 1 033 | 202 / 238 | 57,643 % |

Même en connaissant la réponse sur toutes ces heures, changer la décision **uniquement à l’émission** ne peut atteindre 60 % sur ce lot. Ce plafond ne s’applique pas à un modèle qui utiliserait une boucle précédente à d’autres instants, et ne constitue pas un score prédictif. Aucun nouveau fit ni lecture de réserve. Règle de longueur et labels hérités du premier pilote ; aucun prix ou choix par origine publié.

Rejeu via `PYTHONPATH=. python results/experiments/20261212_h1_loop_length_ceiling/check.py results/experiments/20261212_h1_loop_erased_orientation/check.py`.
