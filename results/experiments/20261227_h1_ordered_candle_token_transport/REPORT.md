# Bougie ordonnée — transport H+1

Préenregistrement [`b85ae66800fa7475185e55755d120a2eb5465f34`](https://github.com/goldaj/trame-chartist-research/commit/b85ae66800fa7475185e55755d120a2eb5465f34). 7 bras, 8758 TRAIN / 2924 DEV, deux segments de 1462 heures chacun, 16 archives Bitstamp natives vérifiées SHA-256, deux rejouées avec identité JSON. Fixture des 10 états légaux et invariance d'unité PASS. Réserve fermée.

| Bras | Top1 token % | NLL (nats) | Masse impossible % | Top1 impossible | BA % | Borne delta vs LAST (pp) |
|---|---:|---:|---:|---:|---:|---:|
| PRODUCT-ROOT | 47.469 | 1.08594 | 3.665 | 0 | 50.000 | -7.553 |
| MASK-ROOT | 47.469 | 1.04860 | 0.000 | 0 | 50.000 | -7.553 |
| JOINT-ROOT | 44.494 | 1.02959 | 0.000 | 0 | 50.000 | -7.553 |
| PRODUCT-CURRENT | 51.471 | 1.07756 | 3.630 | 0 | 56.041 | -0.140 |
| MASK-CURRENT | 51.471 | 1.04056 | 0.000 | 0 | 56.041 | -0.140 |
| JOINT-CURRENT | 51.471 | 1.02328 | 0.000 | 0 | 56.041 | -0.140 |
| LAST | — | — | — | — | 56.078 | 0 |

La projection légale élimine 3,630 % de masse impossible en conditionnel et améliore NLL de 0,03700 nats (borne +0,03680) sans changement du top1 ni du sens. Le modèle joint conditionnel réduit encore NLL à 1,02328, gain 0,05428 nats par rapport au produit conditionnel (borne +0,04842). Les trois modèles conditionnels reproduisent la même BA 56,041 % et les mêmes comptes de trois bascules (une réparation/deux dommages) contre LAST 56,078 %, borne −0,140 pp. Le top1 joint passe de 47,469 % produit statique à 51,471 % conditionnel, pas un gain de direction contre LAST. Cohérence distributionnelle retrouvée à H+1, aucune promotion directionnelle.

Bootstrap circulaire 24h séparément dans chaque segment DEV ; aucun franchissement des mois absents. Source Bitstamp, modèle notionnel sans inférer ordre intrabougie. Reproduction `python runner.py H1_Q1Q2 H1_Q3 H1_Q4 H1_2019` avec archives épinglées. CUT historique non apparié. Aucun prix ni prévision par cas publié. 
