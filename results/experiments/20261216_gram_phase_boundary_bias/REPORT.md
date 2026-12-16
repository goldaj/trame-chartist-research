# GRAM — Le placebo de phase dépend aussi des deux bords du bloc

Pour une précédence non circulaire, la somme de toutes les rotations du volume n'est pas forcément nulle. Elle est égale à **nombre de marques fortes de volume × (marque d’amplitude finale − marque d’amplitude initiale)**. Vérifié exactement sur **65 536 couples binaires** de huit positions et leurs **524 288 phases**.

Chaque marque forte du volume traverse chacun des emplacements une fois sous rotation. Dans la somme des coïncidences « volume avant amplitude », restent les amplitudes des emplacements 2 à N, comptées chacune autant de fois qu’il existe de marques de volume. Dans l'autre sens, restent les amplitudes des emplacements 1 à N−1. La différence ne garde que les bords. Ajouter la fausse liaison circulaire annule cette moyenne, mais ne construit pas un voisin temporel valide du même jour. On peut centrer le score sans ajouter cette liaison.

- Quand les deux bords d’amplitude sont différents, le centrage modifie le signe brut de la phase réelle dans **11 440 / 32 768** couples (34,9 %).
- Quand les bords sont identiques, **aucun signe ne change**.
- Après centrage, la proportion de signes positifs et négatifs peut encore différer : somme nulle n'est pas symétrie des catégories. Ce n’est donc pas une justification pour convertir le rang d'une phase en p-value.

Prochaine ablation possible dans un essai opérationnel causal : maintenir la phase observée, et comparer une version avec l’état des deux bords explicite et une version centrée utilisant uniquement le bloc entièrement clôturé. Rien n’est testé sur marché ici. [Protocole](PROTOCOL.md) · [Code](check.py) · [Comptes](results.json) · [Placebo de marché D1](../20261216_d1_volume_precedence_phase_placebo/REPORT.md).
