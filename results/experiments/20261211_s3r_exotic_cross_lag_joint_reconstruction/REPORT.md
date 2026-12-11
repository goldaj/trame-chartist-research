# H1-1298 · Deux relations croisées nécessaires

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/cross_lag_joint_reconstruction_h1_1298.py). Deux replays identiques sur 43 800 origines, **5 498 fermetures (12,55 %)**, 4 212 TRAIN long. Seule la nécessité des deux relations est testée, pas la résolution d'une ambiguïté ancienne impossible.

- **55,684 % contre 55,714 % CUT**, −0,030 point ; IC95 % apparié [−0,123;+0,070] point. Brier 0,245642 à l'arrondi sur les deux bras.
- Retirer la polarité ou garder seulement l'ambiguïté de base, en plus de la durée, redonne 55,684 % à l'arrondi ; durée seule 55,707 %. Une direction seule est à 55,694 % ou 55,722 % selon sa définition, sans promotion. Utiliser la force de la mèche au lieu de l'amplitude de mouvement : 55,672 %.
- Routage limité aux clôtures : 55,705 %, légèrement sous la durée/histogramme routés 55,707 %. La couverture n'était pas la difficulté ici ; aucune preuve de gain. Réserve fermée.

[Métriques](metrics.json).
