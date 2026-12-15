# D1 · Le Brent retardé ne relève pas TWIN

| Bras | Précision équilibrée | Brier | Réparées / dégradées |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,2477358 | 0 / 0 |
| Âge seul J−3 | 53,919 % | 0,2477380 | 6 / 17 |
| Âge + variation Brent J−3 | 53,860 % | 0,2477384 | 5 / 17 |
| Âge seul J−10 | 54,046 % | 0,2477472 | 8 / 17 |
| Âge + variation Brent J−10 | 54,046 % | 0,2477475 | 8 / 17 |

1 826 jours BTC Bitstamp 2017–21 ; 1 780 impressions non manquantes de la [série FRED/EIA DCOILBRENTEU](https://fred.stlouisfed.org/series/DCOILBRENTEU), couverture complète des deux calendriers sur ce support. Aucune variation Brent ne répare l’effet calendrier : écart J−3 contre TWIN −0,661 point, IC mensuel apparié [−1,204 ; −0,161] ; effet additionnel face à l’âge [−0,182 ; 0,000] point. Ridge résiduel .1 sans intercept, amorti par 0,5, minimum 90 cas TRAIN, donc premier pli inchangé. Pas de preuve d'absence de signal Brent en général : la série n’est pas horodatée à la première publication et la variation est fortement amortie. Aucune sélection de paramètres suivant ces scores.

Rejouer depuis la racine du corpus, `PYTHONPATH=. python check.py chemin/DCOILBRENTEU-20150101-20211224.csv` ; deux empreintes et scores annuels dans metrics.json. Contrôle UTC local et mutation d’une future observation réussis. Réserve fermée ; aucun prix ou résultat par jour diffusé.
