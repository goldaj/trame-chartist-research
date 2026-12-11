# GRAM · Deux phases de bougies agrégées donnent des votes opposés

Sur un préfixe pair de lettres (déplacements −2, −1, +1, +2), agréger en paires contiguës. Deux lectures d'une seule et même plage : paires depuis le premier indice ou décalées d'un indice, avec deux singletons aux extrémités. Chaque agrégat vote selon le signe de son déplacement ; le vote est pondéré par le nombre de lettres, donc les deux lectures couvrent les mêmes lettres avec le même poids total. Après accord strict sur le préfixe pair précédent, fermer lorsque les deux votes sont non nuls et de signes opposés. Les égalités n'entrent pas dans l'événement. Premier instant 6 ou 8.

## Synthétique

65 536 mots : **364 fermetures (0,56 %)**, 192 à six et 172 à huit. Sans poids des extrémités corrigé : 1 048 ; en ne demandant pas l'accord précédent : 3 268 ; en acceptant qu'une lecture soit simplement nulle : 11 704. Les témoins sont préspécifiés séparément. Exemple `−2,−2,−2,1,1,−1,2,1` : votes (−4,−2) puis (−2,+2). La permutation `−2,−2,−2,1,1,−1,1,2` a le même histogramme mais ne ferme pas.

## Rejeu prévu

Mêmes périodes de prévision, fermer et conserver la phase, l'écart de votes, et la durée. Désactiver le fit si moins de 40 fermetures TRAIN. Témoins : sans phase, durée, sans poids, absence de condition précédente, zone nulle, ordre inverse et histogramme sur le même masque. Aucun score de marché ; deux sorties identiques.

[Code](../../../research/trame_parallel/gram_paired_block_vote_phase.py) · [Métriques](metrics.json).
