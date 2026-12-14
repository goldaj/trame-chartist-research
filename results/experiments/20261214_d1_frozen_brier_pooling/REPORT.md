# J+1 — Le mélange amortit légèrement les probabilités mais dégrade la direction

Mêmes 1 826 clôtures UTC, probabilités gelées, aucun fit.

| Part DAILY | Brier (plus bas = meilleur) | Précision équilibrée | Réparées / dégradées vs TWIN |
|---:|---:|---:|---:|
| 0 % : TWIN | 0,247736 | 54,521 % | 0 / 0 |
| 25 % | 0,247699 | 54,021 % | 42 / 50 |
| 50 % : primaire | 0,247719 | 53,360 % | 90 / 108 |
| 100 % : DAILY | 0,247931 | 52,285 % | 250 / 280 |

À 50 %, la diversification réduit l’erreur quadratique de 0,000115, un peu plus que le coût de la moins bonne tête (0,000098). La différence totale −0,000017 a un IC95 descriptif [−0,000399 ; +0,000363]. Le signe de la différence varie selon l’année, et les meilleures probabilités nominales ne se transposent pas en meilleures décisions. Ne pas sélectionner le poids après coup ; aucune promotion. UTC vérifié sur les trois fixtures, réserve fermée.

Protocole `8604f97680fd2a56168a6c4290661872476d73b3`, rejeu `OPENBLAS_NUM_THREADS=1 python run.py CHEMIN_PRÉVISIONS_TWIN_GELÉES`. L’entrée n’est pas publiée.
