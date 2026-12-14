# VALID · Le résultat de la tresse J+1 ne se réplique pas en 2018–2019

Le [58,598 % sur 2021](../20261214_d1_braid_invariance_open/REPORT.md) ne se retrouve pas sur deux années antérieures. Même règle de fermeture, normalisation sans centrage et λ gelés ; seul le coefficient est ajusté chronologiquement sur l'année précédente (362 puis 365 dates d'apprentissage).

| Cibles | TWIN | Tresse pondérée | Signe masqué | Signe seul |
|---|---:|---:|---:|---:|
| 2018 (365) | 49,917 % | 46,156 % | 47,230 % | 43,754 % |
| 2019 (365) | 52,500 % | 52,634 % | 52,102 % | 51,521 % |
| Ensemble (730) | 51,322 % | 49,499 % | 49,782 % | 47,697 % |

La tresse pondérée corrige **70** erreurs et en ajoute **83** sur les 730 jours ; son Brier se dégrade de **0,251503 à 0,253426**. L'écart équilibré de **−1,823 point** a un intervalle par mois UTC **[−4,647 ; +1,194] points**. En 2019, le petit +0,134 point ne s'accompagne pas d'une amélioration du Brier. L'activation (213 et 219 jours, contre 211 en 2021) ne s'effondre pas : c'est la valeur de la correction qui ne se transfère pas. Les 298 journées ouvertes gardent exactement TWIN dans les deux bras masqués.

Ne pas promouvoir ni ajuster d'après les meilleurs mois. Ces années distinctes du pilote appartiennent au corpus exploratoire, pas à une réserve de confirmation. Précontrôle UTC et empreintes d'archives vérifiés ; aucune donnée d'entrée 2020/21 utilisée pour l'ajustement ou l'évaluation de ce rejeu, réserve intacte. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
