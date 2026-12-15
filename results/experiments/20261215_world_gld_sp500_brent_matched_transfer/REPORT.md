# WORLD · L’avantage change de marché quand on apparie les dates et le budget

1 242 dates d’observation communes ; mêmes 483 cas d’apprentissage, 493 tests 2019–20 et 243 en 2021 par actif. Les échantillons des trois actifs restent dépendants. Les heures de clôture et disponibilités diffèrent : ce sont des cibles entre dates communes, non un signal multi-marché synchronisé ou une simulation en temps réel.

| Cible | 2019–20 : rendements → boucle stricte | 2021 : rendements → boucle stricte |
|---|---:|---:|
| GLD | 48,361 → 48,025 % | 48,107 → 49,367 % |
| S&P 500 | 46,853 → 48,903 % | 48,981 → 48,284 % |
| Brent | 49,591 → 48,618 % | 49,791 → 50,282 % |

Le Brent, qui semblait gagner sur ses séances natives, perd 0,973 point en 2019–20 à cohortes appariées. C’est le S&P 500 qui affiche le plus gros gain ponctuel (+2,050 points, IC95 [−0,326 ; +4,406]) en 2019–20, puis il le perd en 2021. Aucun des six gains stricts n’a un IC excluant zéro. Le contraste entre les gains des marchés n’est pas concluant non plus, y compris Brent moins S&P 500 en 2019–20 [−6,004 ; +0,128] points. La boucle libre et les Brier sont dans les agrégats ; ne pas choisir une règle après avoir vu ces résultats.

Rejouer `OPENBLAS_NUM_THREADS=1 python check.py glD-pre2022.json sp500-2017-2021.csv brent-pre2022.csv` (empreintes dans metrics.json). Pour l’extraction GLD et ses limites, voir [le reçu d’archive](../20261215_world_gld_sponsor_archive_receipt/REPORT.md). Les calendriers des sources [S&P 500](https://fred.stlouisfed.org/series/SP500) et [Brent](https://fred.stlouisfed.org/series/DCOILBRENTEU) ne prouvent pas la première disponibilité. Aucun prix ou cas individuel diffusé, réserve fermée.
