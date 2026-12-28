# J+1 · résidu inter-actifs à coefficient estimé causalement

[Protocole avant score](https://github.com/goldaj/trame-chartist-research/blob/de81c316bd5bfc065c8c225ec182a0d8427c4e56/results/experiments/20261228_world_d1_peer_rolling_beta_residual/PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json).

88 évaluations, 16 SHA, 243 fixtures pente exacte et zéro. Quatre cibles, 330/695 TRAIN et 365/731 DEV. Le coefficient de réaction au panier égal des autres actifs est ajusté exclusivement sur les rendements déjà achevés avant le rendement courant. L'overlay utilise le signe du résidu courant pour prévoir le **prochain** signe. Il ne suppose pas de lien causal économique.

| Cible | DEV | LAST | COUNT | UNIT-RES | ROLL30 | SHIFT-FIT | Borne ROLL30 vs COUNT |
|---|---|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51,005 | 51,968 | 51,735 | 51,985 | 51,055 | -1,096 |
| ETH | 2019 | 56,510 | 53,396 | 47,936 | 53,385 | 54,738 | -1,869 |
| XRP | 2019 | 58,100 | 56,689 | 54,955 | 55,664 | 56,433 | -2,802 |
| LTC | 2019 | 53,709 | 54,332 | 55,218 | 54,955 | 55,165 | -1,239 |
| BTC | 2020–21 | 57,362 | 59,011 | 57,815 | 52,076 | 58,909 | -9,533 |
| ETH | 2020–21 | 55,271 | 55,506 | 56,031 | 56,087 | 57,026 | -0,801 |
| XRP | 2020–21 | 56,684 | 57,029 | 56,412 | 56,671 | 57,483 | -1,052 |
| LTC | 2020–21 | 53,245 | 51,533 | 50,593 | 50,707 | 50,858 | -1,960 |

Pour BTC, ROLL30 distingue 168/731 résidus signés de UNIT, 85 de FIXED, 80 d'EXPANDING, 227 de SHIFT-FIT. Le coefficient est positif sur le lot avec seulement neuf jours au-dessus de 1. Pourtant ROLL30 52,076 % contre COUNT 59,011 %, 50 réparations/105 dégradations, −55 réponses justes, borne −9,533. Le contrôle SHIFT-FIT, qui désaligne les paires pendant l'ajustement, obtient 58,909 %, seulement trois bascules face à COUNT, −1 réponse juste. Il ne justifie pas une relation directionnelle nouvelle ; il souligne que l'estimation contemporaine habituelle du panier ne produit pas un résidu utile au signe futur. UNIT-RES 57,815 % reste devant ROLL30.

ETH SHIFT-FIT 57,026 % en 2020–21 vs COUNT 55,506 mais borne −0,067, et ne justifie pas la bonne temporalité du couplage. LTC simple PEER-MEAN 54,379 % vs COUNT 51,533, borne +0,766 mais c'est le témoin sans résidu, non une validation de beta. Aucun transfert robuste pour le mécanisme proposé. Ne pas retoucher les fenêtres 30 jours.

Les scores CUT/TWIN restent descriptifs, vecteurs non appariés. Réserve fermée, aucun prix, coefficient, prévision par origine, rendement de trading ou ordre publié. Recherche non commerciale.
