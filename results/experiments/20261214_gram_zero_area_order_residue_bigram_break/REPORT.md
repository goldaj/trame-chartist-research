# Le résidu à aire nulle dépasse les bigrammes à 12 pas

Énumération intégrale des premiers retours de longueur 12 et 14. Gardes : aucun retour à l'origine avant le dernier pas, aire verticale nulle corroborée par le déterminant discret, et comparaison de la pile vide ou non.

| Pas | Premiers retours d'aire nulle | Avec résidu | Cellules mixtes après bigrammes | Après trigrammes |
|---|---:|---:|---:|---:|
| 12 | 55 256 | 16 776 (30,36 %) | 116 / 9 992 | 0 / 50 136 |
| 14 | 615 032 | 260 752 (42,40 %) | 1 836 / 39 144 | 424 / 516 316 |

**Premier échec des bigrammes dans le périmètre** : à 12 pas `RRLURULRDLDL` s'efface, `RRLRURDLULDL` laisse `RRURDLULDL`. Aucun désaccord jusqu'à 10 selon le [test précédent](../20261214_gram_zero_area_order_residue/REPORT.md). **Les trigrammes échouent à 14 pas** : `RRRLLURDRLULDL` s'efface, `RRRLURDRLLULDL` laisse également `RRURDLULDL`. Paires de même longueur, même histogramme et même premier/dernier pas (et même aire nulle) ; à 14, mêmes bigrammes et trigrammes linéaires. Les deux tests d'aire et la relecture des piles passent. Calcul hôte terminé dans le budget de 60 s. Aucun prix lu, aucun score BTC ou preuve au-delà de 14. Reproduction : `node zero_area_bigram_break.js`.
