# Contrastes ciblés, ajoutés après calcul

Différence de log-loss appariée (bits/origine). Négatif favorise le premier bras.
Intervalles descriptifs à 95 %, 1 000 rééchantillonnages d'épisodes au sein des cohortes.
Sélection après lecture du run ; pas de correction multiple ni test confirmatoire.

| Monde | Bras | Témoin | Δ | IC 95 % |
|---|---|---|---:|---|
| iid | CX1_32 | PRIOR | +0.0365 | [+0.0209 ; +0.0532] |
| shape | CX1_96 | CX1_32 | +0.0020 | [-0.0137 ; +0.0168] |
| shape | CX1_192 | CX1_32 | +0.0026 | [-0.0175 ; +0.0222] |
| shape | CX1_COPIES | CX1_32 | -0.0050 | [-0.0262 ; +0.0145] |
| shape | CX1_NOISE | CX1_32 | +0.0101 | [-0.0071 ; +0.0267] |
| innovation | CX1_96 | CX1_32 | -0.0426 | [-0.0592 ; -0.0274] |
| innovation | CX1_192 | CX1_96 | +0.0055 | [-0.0099 ; +0.0229] |
| innovation | CX1_96 | CX1_COPIES | -0.0651 | [-0.0886 ; -0.0433] |
| innovation | I1 | I1_BASE | +0.0187 | [-0.0035 ; +0.0413] |
| event | E1 | LAG12_LOGIT | +0.0101 | [-0.0240 ; +0.0409] |
| wick | B1 | B1_RAW | -0.2986 | [-0.3210 ; -0.2769] |
| text | L1b_WORD | L1b_META | -0.3027 | [-0.3354 ; -0.2707] |
