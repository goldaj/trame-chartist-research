# H+1 · L’ancienneté des mouvements annulés n’améliore pas CUT

Deux conventions lisent exactement les mêmes 12 rendements : annuler d’abord le mouvement opposé le plus ancien (FIFO) ou le plus récent (LIFO). Cela change l’âge attribué, pas les montants appariés. Dans la fixture +1, +2, −1, le délai est de **2 heures en FIFO contre 1 en LIFO**, pour le même montant annulé. En réel, la forme n’améliore pas la décision.

| Bras | 2020, 8 760 h | 2021, 8 759 h |
|---|---:|---:|
| CUT | 56,819 % | 53,813 % |
| Rendements récapitulés | 56,686 % | 53,859 % |
| FIFO | 56,785 % | 53,749 % |
| LIFO | 56,790 % | 53,878 % |
| FIFO sur ordre renversé | 56,608 % | 53,695 % |

FIFO fait 53 corrections et 56 dommages en 2020, puis 68 corrections et 74 dommages en 2021 (écart à CUT IC95 % −0,352 à +0,218 pp). LIFO ne réplique pas une amélioration et a un Brier plus mauvais que le témoin renversé sur les deux lots. L’ordre renversé est un témoin interne, pas une permutation statistique indépendante. Ce test ne justifie pas de relancer les mêmes données avec des durées optimisées.

[Protocole](PROTOCOL.md) gelé au commit `2f593a6596fa0605f7e4a563f40838d1170ab7ff`. 8 651 origines TRAIN 2019; 8 652/8 760 et 8 665/8 759 éligibles, CUT ailleurs. Mutation de la bougie t, lacune et invariants de masse vérifiés. Rejeu CPU monothread : `python check.py <archives-BTCUSDT> <CUT-gelé> ../20261215_h1_trade_size_regime/check.py`. [Résultats agrégés et empreintes](metrics.json), [code](check.py). Réserve fermée.