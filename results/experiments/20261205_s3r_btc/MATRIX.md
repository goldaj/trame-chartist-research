# Matrice appariée BTC/USD Bitstamp

**432 fits**, 12 réglages par grammaire × objectif × horizon, sur les mêmes origines et les mêmes graines. Période 2020–2021 exploratoire, pas un test vierge.
BA en %, Δ BA en points face à G0a. Les intervalles en Δ BA et Δ prix rééchantillonnent les mois ; pas de correction de multiplicité ni de confirmation. MAE prix rapportée au cours à l’origine en bps. Brier skill : gain face à la fréquence TRAIN, pas à une prévision de difficulté variable. Un bras monoclasse annonce ≥ 99 % d'une seule direction.

## D1 — 2876 TRAIN / 731 MONITOR

MAE bps de persistance 281.037, de drift 279.791, de Ridge continu 284.568.

### Huber seul

| Langage | BA % | Δ BA [IC 95 %] | MAE prix bps | Δ prix [IC 95 %] | MAE amp. bps | Brier | Mono/12 |
|---|---:|---|---:|---|---:|---:|---:|
| G0a | 49.87 | +0.00 [+0.00 ; +0.00] | 283.485 | +0.000 [+0.000 ; +0.000] | 245.150 | n/a | 5 |
| G0b | 49.75 | -0.13 [-0.25 ; -0.01] | 283.476 | -0.010 [-0.066 ; +0.044] | 245.152 | n/a | 5 |
| G1 | 48.48 | -1.39 [-2.51 ; -0.24] | 282.799 | -0.686 [-1.755 ; +0.504] | 253.519 | n/a | 8 |
| G2 | 51.38 | +1.50 [+0.15 ; +2.63] | 281.118 | -2.368 [-3.258 ; -1.356] | 248.224 | n/a | 1 |
| CX1-32 | 49.76 | -0.11 [-1.20 ; +0.96] | 284.366 | +0.881 [-0.594 ; +2.335] | 241.152 | n/a | 2 |
| CX1-96 | 50.83 | +0.95 [-0.33 ; +2.14] | 283.715 | +0.230 [-1.414 ; +1.828] | 241.124 | n/a | 0 |

Détail des configurations : BA moyenne sur trois graines.

| Largeur / profondeur | G0a | G0b | G1 | G2 | CX1-32 | CX1-96 |
|---|---:|---:|---:|---:|---:|---:|
| 16 / 1 | 50.79 | 50.79 | 48.36 | 52.22 | 50.28 | 51.55 |
| 16 / 2 | 49.44 | 49.30 | 48.24 | 51.33 | 50.14 | 50.60 |
| 32 / 1 | 49.98 | 49.85 | 48.37 | 50.79 | 49.20 | 51.46 |
| 32 / 2 | 49.29 | 49.05 | 48.95 | 51.17 | 49.44 | 49.70 |

Par périodes ou régimes : BA moyenne sur grille. Les tertiles de volatilité sont calculés sur l'écart type des retours passés TRAIN ; les tertiles d'amplitude réalisée sont descriptifs uniquement (inconnus à l'origine).

| Sous-groupe | N | G0a | CX1-32 | CX1-96 | Δ 96−G0a |
|---|---:|---:|---:|---:|---:|
| 2020 | 366 | 50.33 | 49.63 | 51.27 | +0.94 |
| 2021 | 365 | 49.30 | 49.64 | 50.02 | +0.72 |
| Vol. passée 1 | 118 | 51.15 | 52.60 | 54.48 | +3.32 |
| Vol. passée 2 | 416 | 50.36 | 48.93 | 49.72 | -0.64 |
| Vol. passée 3 | 197 | 48.25 | 49.70 | 50.99 | +2.74 |
| Amplitude réalisée 1 | 190 | 49.08 | 48.69 | 49.26 | +0.18 |
| Amplitude réalisée 2 | 260 | 47.68 | 47.32 | 49.99 | +2.30 |
| Amplitude réalisée 3 | 281 | 52.55 | 52.74 | 52.63 | +0.08 |

### Huber + direction (BCE)

| Langage | BA % | Δ BA [IC 95 %] | MAE prix bps | Δ prix [IC 95 %] | MAE amp. bps | Brier | Mono/12 |
|---|---:|---|---:|---|---:|---:|---:|
| G0a | 50.24 | +0.00 [+0.00 ; +0.00] | 282.093 | +0.000 [+0.000 ; +0.000] | 247.716 | 0.249 | 8 |
| G0b | 50.23 | -0.01 [-0.08 ; +0.06] | 282.121 | +0.028 [-0.025 ; +0.079] | 247.614 | 0.249 | 8 |
| G1 | 50.64 | +0.40 [-0.04 ; +0.90] | 281.684 | -0.409 [-1.200 ; +0.419] | 253.388 | 0.249 | 10 |
| G2 | 51.77 | +1.53 [+0.63 ; +2.39] | 280.997 | -1.096 [-1.727 ; -0.383] | 248.492 | 0.248 | 1 |
| CX1-32 | 50.74 | +0.50 [-0.35 ; +1.31] | 284.075 | +1.982 [+0.201 ; +3.755] | 240.388 | 0.251 | 1 |
| CX1-96 | 51.79 | +1.55 [-0.05 ; +3.10] | 283.281 | +1.188 [-0.439 ; +2.745] | 240.702 | 0.251 | 0 |

Détail des configurations : BA moyenne sur trois graines.

| Largeur / profondeur | G0a | G0b | G1 | G2 | CX1-32 | CX1-96 |
|---|---:|---:|---:|---:|---:|---:|
| 16 / 1 | 50.68 | 50.68 | 51.32 | 53.20 | 50.94 | 52.38 |
| 16 / 2 | 50.18 | 50.18 | 51.24 | 52.02 | 50.85 | 52.11 |
| 32 / 1 | 50.12 | 50.12 | 50.00 | 51.04 | 50.52 | 51.29 |
| 32 / 2 | 49.98 | 49.94 | 50.00 | 50.82 | 50.65 | 51.39 |

Par périodes ou régimes : BA moyenne sur grille. Les tertiles de volatilité sont calculés sur l'écart type des retours passés TRAIN ; les tertiles d'amplitude réalisée sont descriptifs uniquement (inconnus à l'origine).

| Sous-groupe | N | G0a | CX1-32 | CX1-96 | Δ 96−G0a |
|---|---:|---:|---:|---:|---:|
| 2020 | 366 | 50.51 | 50.92 | 52.79 | +2.29 |
| 2021 | 365 | 50.02 | 50.47 | 50.34 | +0.32 |
| Vol. passée 1 | 118 | 50.06 | 52.44 | 56.54 | +6.48 |
| Vol. passée 2 | 416 | 50.12 | 49.93 | 50.64 | +0.52 |
| Vol. passée 3 | 197 | 50.65 | 51.44 | 51.49 | +0.85 |
| Amplitude réalisée 1 | 190 | 50.04 | 50.75 | 51.47 | +1.44 |
| Amplitude réalisée 2 | 260 | 50.34 | 49.53 | 51.72 | +1.38 |
| Amplitude réalisée 3 | 281 | 50.30 | 51.74 | 51.95 | +1.65 |

## H1 — 4096 TRAIN / 1024 MONITOR

MAE bps de persistance 55.477, de drift 55.478, de Ridge continu 55.241.

### Huber seul

| Langage | BA % | Δ BA [IC 95 %] | MAE prix bps | Δ prix [IC 95 %] | MAE amp. bps | Brier | Mono/12 |
|---|---:|---|---:|---|---:|---:|---:|
| G0a | 51.20 | +0.00 [+0.00 ; +0.00] | 56.255 | +0.000 [+0.000 ; +0.000] | 47.882 | n/a | 8 |
| G0b | 51.19 | -0.01 [-0.19 ; +0.15] | 56.252 | -0.003 [-0.012 ; +0.008] | 47.942 | n/a | 8 |
| G1 | 51.19 | -0.01 [-0.36 ; +0.31] | 56.127 | -0.128 [-0.186 ; -0.071] | 48.713 | n/a | 6 |
| G2 | 50.86 | -0.34 [-0.88 ; +0.16] | 56.098 | -0.157 [-0.277 ; -0.023] | 49.220 | n/a | 0 |
| CX1-32 | 51.76 | +0.55 [-0.15 ; +1.24] | 56.047 | -0.208 [-0.486 ; +0.056] | 48.234 | n/a | 1 |
| CX1-96 | 52.64 | +1.44 [+0.05 ; +2.79] | 56.003 | -0.251 [-0.622 ; +0.109] | 48.121 | n/a | 1 |

Détail des configurations : BA moyenne sur trois graines.

| Largeur / profondeur | G0a | G0b | G1 | G2 | CX1-32 | CX1-96 |
|---|---:|---:|---:|---:|---:|---:|
| 16 / 1 | 51.32 | 51.37 | 51.38 | 50.94 | 52.27 | 53.35 |
| 16 / 2 | 51.25 | 51.33 | 51.22 | 50.78 | 51.99 | 52.78 |
| 32 / 1 | 50.98 | 50.98 | 51.08 | 50.72 | 51.76 | 52.58 |
| 32 / 2 | 51.26 | 51.10 | 51.10 | 51.02 | 51.00 | 51.86 |

Par périodes ou régimes : BA moyenne sur grille. Les tertiles de volatilité sont calculés sur l'écart type des retours passés TRAIN ; les tertiles d'amplitude réalisée sont descriptifs uniquement (inconnus à l'origine).

| Sous-groupe | N | G0a | CX1-32 | CX1-96 | Δ 96−G0a |
|---|---:|---:|---:|---:|---:|
| 2020 | 513 | 51.68 | 52.09 | 52.76 | +1.09 |
| 2021 | 511 | 50.78 | 51.53 | 52.56 | +1.79 |
| Vol. passée 1 | 207 | 51.36 | 51.41 | 51.50 | +0.14 |
| Vol. passée 2 | 517 | 51.04 | 51.28 | 52.04 | +1.00 |
| Vol. passée 3 | 300 | 51.42 | 52.86 | 54.42 | +3.00 |
| Amplitude réalisée 1 | 296 | 50.57 | 51.73 | 53.43 | +2.86 |
| Amplitude réalisée 2 | 347 | 51.75 | 51.75 | 53.13 | +1.38 |
| Amplitude réalisée 3 | 381 | 50.98 | 51.40 | 51.26 | +0.28 |

### Huber + direction (BCE)

| Langage | BA % | Δ BA [IC 95 %] | MAE prix bps | Δ prix [IC 95 %] | MAE amp. bps | Brier | Mono/12 |
|---|---:|---|---:|---|---:|---:|---:|
| G0a | 51.90 | +0.00 [+0.00 ; +0.00] | 55.940 | +0.000 [+0.000 ; +0.000] | 49.281 | 0.252 | 3 |
| G0b | 51.99 | +0.09 [-0.11 ; +0.30] | 55.836 | -0.103 [-0.148 ; -0.062] | 49.428 | 0.252 | 2 |
| G1 | 51.99 | +0.09 [-0.57 ; +0.84] | 55.991 | +0.052 [-0.065 ; +0.163] | 48.808 | 0.252 | 1 |
| G2 | 52.15 | +0.25 [-0.39 ; +0.94] | 56.041 | +0.102 [-0.125 ; +0.327] | 48.508 | 0.252 | 0 |
| CX1-32 | 53.01 | +1.11 [+0.05 ; +2.14] | 55.967 | +0.027 [-0.294 ; +0.358] | 48.499 | 0.252 | 2 |
| CX1-96 | 53.65 | +1.75 [-0.24 ; +3.68] | 56.026 | +0.086 [-0.428 ; +0.574] | 47.941 | 0.252 | 0 |

Détail des configurations : BA moyenne sur trois graines.

| Largeur / profondeur | G0a | G0b | G1 | G2 | CX1-32 | CX1-96 |
|---|---:|---:|---:|---:|---:|---:|
| 16 / 1 | 52.70 | 53.14 | 52.98 | 53.00 | 54.38 | 53.93 |
| 16 / 2 | 52.17 | 52.01 | 52.32 | 52.59 | 53.68 | 53.36 |
| 32 / 1 | 51.59 | 51.40 | 51.48 | 51.69 | 52.38 | 53.45 |
| 32 / 2 | 51.14 | 51.39 | 51.19 | 51.34 | 51.60 | 53.86 |

Par périodes ou régimes : BA moyenne sur grille. Les tertiles de volatilité sont calculés sur l'écart type des retours passés TRAIN ; les tertiles d'amplitude réalisée sont descriptifs uniquement (inconnus à l'origine).

| Sous-groupe | N | G0a | CX1-32 | CX1-96 | Δ 96−G0a |
|---|---:|---:|---:|---:|---:|
| 2020 | 513 | 52.82 | 53.66 | 54.16 | +1.33 |
| 2021 | 511 | 51.00 | 52.46 | 53.23 | +2.22 |
| Vol. passée 1 | 207 | 51.84 | 52.68 | 53.02 | +1.17 |
| Vol. passée 2 | 517 | 51.62 | 52.36 | 52.32 | +0.71 |
| Vol. passée 3 | 300 | 52.45 | 54.39 | 56.43 | +3.98 |
| Amplitude réalisée 1 | 296 | 51.38 | 53.50 | 55.29 | +3.91 |
| Amplitude réalisée 2 | 347 | 52.13 | 52.78 | 53.64 | +1.51 |
| Amplitude réalisée 3 | 381 | 51.82 | 52.37 | 51.87 | +0.05 |

## M1 — 4096 TRAIN / 1024 MONITOR

MAE bps de persistance 8.842, de drift 8.865, de Ridge continu 9.475.

### Huber seul

| Langage | BA % | Δ BA [IC 95 %] | MAE prix bps | Δ prix [IC 95 %] | MAE amp. bps | Brier | Mono/12 |
|---|---:|---|---:|---|---:|---:|---:|
| G0a | 52.56 | +0.00 [+0.00 ; +0.00] | 8.977 | +0.000 [+0.000 ; +0.000] | 7.209 | n/a | 1 |
| G0b | 52.08 | -0.47 [-1.24 ; +0.43] | 8.978 | +0.001 [-0.036 ; +0.034] | 7.288 | n/a | 1 |
| G1 | 52.19 | -0.36 [-0.71 ; -0.01] | 8.963 | -0.014 [-0.066 ; +0.033] | 7.237 | n/a | 2 |
| G2 | 51.63 | -0.92 [-2.07 ; +0.33] | 8.955 | -0.023 [-0.102 ; +0.067] | 7.397 | n/a | 0 |
| CX1-32 | 51.67 | -0.89 [-2.35 ; +0.70] | 8.966 | -0.012 [-0.070 ; +0.046] | 7.313 | n/a | 2 |
| CX1-96 | 51.68 | -0.88 [-2.31 ; +0.61] | 9.032 | +0.055 [-0.018 ; +0.127] | 7.161 | n/a | 2 |

Détail des configurations : BA moyenne sur trois graines.

| Largeur / profondeur | G0a | G0b | G1 | G2 | CX1-32 | CX1-96 |
|---|---:|---:|---:|---:|---:|---:|
| 16 / 1 | 52.73 | 52.44 | 52.53 | 52.22 | 51.99 | 52.07 |
| 16 / 2 | 52.60 | 51.95 | 52.53 | 52.06 | 52.12 | 52.42 |
| 32 / 1 | 52.48 | 51.63 | 52.35 | 51.37 | 50.78 | 50.97 |
| 32 / 2 | 52.41 | 52.31 | 51.36 | 50.87 | 51.77 | 51.26 |

Par périodes ou régimes : BA moyenne sur grille. Les tertiles de volatilité sont calculés sur l'écart type des retours passés TRAIN ; les tertiles d'amplitude réalisée sont descriptifs uniquement (inconnus à l'origine).

| Sous-groupe | N | G0a | CX1-32 | CX1-96 | Δ 96−G0a |
|---|---:|---:|---:|---:|---:|
| 2020 | 484 | 53.25 | 52.29 | 52.14 | -1.10 |
| 2021 | 540 | 51.93 | 51.23 | 51.33 | -0.60 |
| Vol. passée 1 | 545 | 51.84 | 51.60 | 51.13 | -0.71 |
| Vol. passée 2 | 348 | 51.58 | 51.22 | 51.17 | -0.40 |
| Vol. passée 3 | 131 | 55.89 | 53.36 | 53.80 | -2.08 |
| Amplitude réalisée 1 | 287 | 50.45 | 49.21 | 48.97 | -1.48 |
| Amplitude réalisée 2 | 476 | 51.34 | 51.96 | 51.57 | +0.23 |
| Amplitude réalisée 3 | 261 | 56.84 | 53.86 | 54.68 | -2.16 |

### Huber + direction (BCE)

| Langage | BA % | Δ BA [IC 95 %] | MAE prix bps | Δ prix [IC 95 %] | MAE amp. bps | Brier | Mono/12 |
|---|---:|---|---:|---|---:|---:|---:|
| G0a | 52.11 | +0.00 [+0.00 ; +0.00] | 9.045 | +0.000 [+0.000 ; +0.000] | 7.059 | 0.250 | 0 |
| G0b | 51.50 | -0.61 [-1.62 ; +0.42] | 8.993 | -0.052 [-0.107 ; -0.001] | 7.254 | 0.250 | 0 |
| G1 | 52.23 | +0.12 [-0.57 ; +0.83] | 8.983 | -0.063 [-0.130 ; -0.003] | 7.227 | 0.250 | 0 |
| G2 | 52.08 | -0.03 [-1.07 ; +1.17] | 8.965 | -0.080 [-0.160 ; -0.002] | 7.339 | 0.250 | 0 |
| CX1-32 | 52.02 | -0.08 [-1.16 ; +0.99] | 8.958 | -0.088 [-0.155 ; -0.029] | 7.385 | 0.250 | 0 |
| CX1-96 | 52.62 | +0.52 [-0.59 ; +1.58] | 9.019 | -0.026 [-0.116 ; +0.060] | 7.272 | 0.251 | 0 |

Détail des configurations : BA moyenne sur trois graines.

| Largeur / profondeur | G0a | G0b | G1 | G2 | CX1-32 | CX1-96 |
|---|---:|---:|---:|---:|---:|---:|
| 16 / 1 | 52.47 | 51.86 | 52.91 | 52.12 | 52.60 | 52.51 |
| 16 / 2 | 52.24 | 51.84 | 52.56 | 52.49 | 52.08 | 53.55 |
| 32 / 1 | 51.77 | 51.24 | 51.65 | 52.28 | 52.25 | 52.52 |
| 32 / 2 | 51.95 | 51.05 | 51.80 | 51.43 | 51.17 | 51.91 |

Par périodes ou régimes : BA moyenne sur grille. Les tertiles de volatilité sont calculés sur l'écart type des retours passés TRAIN ; les tertiles d'amplitude réalisée sont descriptifs uniquement (inconnus à l'origine).

| Sous-groupe | N | G0a | CX1-32 | CX1-96 | Δ 96−G0a |
|---|---:|---:|---:|---:|---:|
| 2020 | 484 | 53.42 | 52.59 | 53.70 | +0.28 |
| 2021 | 540 | 50.98 | 51.44 | 51.61 | +0.63 |
| Vol. passée 1 | 545 | 51.97 | 51.05 | 51.43 | -0.54 |
| Vol. passée 2 | 348 | 51.37 | 52.20 | 52.52 | +1.15 |
| Vol. passée 3 | 131 | 52.95 | 52.10 | 54.04 | +1.09 |
| Amplitude réalisée 1 | 287 | 50.22 | 49.72 | 49.55 | -0.67 |
| Amplitude réalisée 2 | 476 | 51.27 | 51.48 | 52.83 | +1.56 |
| Amplitude réalisée 3 | 261 | 55.49 | 55.09 | 55.19 | -0.31 |

