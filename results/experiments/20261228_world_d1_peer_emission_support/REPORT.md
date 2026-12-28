# J+1 · alphabet de transition des autres actifs

[Protocole avant score](https://github.com/goldaj/trame-chartist-research/blob/aa50bfebfca6de3dc2a8f323e5d9033e3de688d8/results/experiments/20261228_world_d1_peer_emission_support/PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json).

96 évaluations : 32/32 relectures des quatre témoins exactement conformes (BA, brut, NLL), 64 nouvelles évaluations. 1 936 fixtures et 187 792 contrôles d'inclusion d'une grille rationnelle ; 5 808 couples réels futurs vérifiés a posteriori dans l'enveloppe causale, zéro exclusion. Fraction exacte ; l'enveloppe des x réels laisse éventuellement des possibilités non réalisables sur une grille de ticks. Les possibilités ne reçoivent aucun poids probabiliste à priori.

| Cible | DEV | LAST | COUNT | ASYM | Borne vs COUNT | SUPPORT | ASYM-LAG |
|---|---|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51,005 | 51,968 | 51,091 | -5,008 | 48,430 | 50,724 |
| ETH | 2019 | 56,510 | 53,396 | 50,406 | -6,652 | 56,334 | 50,651 |
| XRP | 2019 | 58,100 | 56,689 | 55,068 | -5,206 | 54,615 | 54,057 |
| LTC | 2019 | 53,709 | 54,332 | 48,994 | -7,883 | 54,197 | 51,081 |
| BTC | 2020–21 | 57,362 | 59,011 | 49,750 | -13,195 | 55,499 | 54,699 |
| ETH | 2020–21 | 55,271 | 55,506 | 53,158 | -5,162 | 53,199 | 53,558 |
| XRP | 2020–21 | 56,684 | 57,029 | 56,648 | -3,067 | 55,303 | 55,698 |
| LTC | 2020–21 | 53,245 | 51,533 | 51,851 | -2,379 | 51,129 | 53,764 |

Pour BTC sur 2020–21, l'asymétrie des possibilités est non nulle sur 532/731 jours et diffère de sa valeur retardée sur 498 ; ASYM 49,750 % contre COUNT 59,011 %, 124 réparations/186 dégradations, −62 réponses, borne −13,195. SUPPORT 55,499 %, ASYM-LAG 54,699 %. Aucun apport de la forme ou du nombre de transitions. ETH SUPPORT 2019 a +10 réponses vs COUNT et borne +0,253, mais reste sous LAST ; ultérieurement 53,199 % contre COUNT55,506. LTC ASYM-LAG 2020–21 53,764 %, +19 réponses vs COUNT et borne +0,039, mais vs LAST borne −2,359 ; 2019 51,081 vs COUNT54,332. Aucun transfert.

Le contrôle exact de géométrie garantit la possible existence d'une transition, pas sa probabilité ; l'agrégation inter-actifs ne répare pas cette insuffisance. Ne pas élargir ni retuner. À noter comme identité de codage : ASYM et SUPPORT ont nécessairement même parité (somme et différence des deux nombres de couples), et le nominal JOINT inclut donc des cellules impossibles ; ne pas promettre que corriger leur masse améliorerait une décision, antécédents négatifs sur les priors. Les vecteurs CUT/TWIN indisponibles n'ont pas été appariés ; aucune réserve ouverte, prix, poids, prévision individuelle ni conseil de placement publié.
