# H1-287 — RECOIL : le retour après un extrême ne bat pas CUT

Deux ratios par bloc de huit heures : excursion signée jusqu'à la plus forte déviation par rapport à l'ouverture, puis efficacité du trajet après cet instant.

| Variante | Exactitude équilibrée | Brier | Changements vs CUT |
|---|---:|---:|---:|
| CUT gelé | 55,7143 % | 0,245642 | — |
| RECOIL | 55,6493 % | 0,245547 | 1 574 |
| Point milieu fixe | 55,6718 % | 0,245521 | 1 389 |
| Rendements inversés par bloc | 55,5223 % | 0,245545 | 1 437 |

−0,065 point vs CUT, IC95 % apparié [−0,246 ; +0,120], 27/59 mois devant CUT. Le Brier est plus faible que CUT mais moins bon que celui du témoin au milieu fixe. Le poids équilibré des changements (3,596 %) est insuffisant pour combler les 4,286 points de CUT à 60 % même si toutes ces décisions étaient améliorables.

43 800 origines 2017–21 ; fixture de pic égal départagé par première occurrence, plat, futur, trou, échelle et labels ; double calcul identique. Protocole `5b7dd4d275d509a13b08cfd0fd5e2d9f0fa30a17`. Code `research/s3r_exotic/recoil_h1_287.py` ; `python -m research.s3r_exotic.recoil_h1_287 --out exotic287`. [Métriques](metrics.json). Réserves intactes et aucun ordre.
