# D1 : les facteurs scellés restent sous l’histogramme

[Protocole](PROTOCOL.md) · [Code](check.py) · [qualification causale GRAM](../20261213_gram_lyndon_flush/REPORT.md). Rejeu : préparer les caches épinglés `input/` et `daily39/` et lancer dans ce répertoire avec `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1` : `python research/trame_parallel/valid_midnight_marker.py && python check.py`. Fixtures horodatage, suffixe après sentinelle, mutation des labels du mois évalué et repli passées.

| Bras sur 1 826 jours (1 706 ajustables) | Précision équilibrée | Brier | Réparées / ajoutées |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Facteurs Lyndon scellés | 53,478 % | 0,247851 | 56 / 74 |
| Trois blocs fixes | 53,199 % | 0,247655 | 77 / 100 |
| Temps inversé dans la fenêtre déjà close | 53,817 % | 0,247904 | 42 / 55 |
| Alphabet inversé | 53,809 % | 0,247851 | 49 / 61 |
| Histogramme seul | 53,953 % | 0,247818 | 13 / 24 |

Lyndon est à −1,042 point vs TWIN (IC95 mensuel [−2,250 ; +0,167]), −0,474 pt vs histogramme (IC [−1,627 ; +0,740]) et +0,280 pt vs blocs fixes (IC [−1,250 ; +1,665]). Tous les bras ont la même fenêtre close de 18 h, la même heure d’émission et le même seuil. Les facteurs ne sont pas introduits aux dates de leurs frontières rétrospectives. Ce décodeur ne profite pas d’un langage plus expressif que l’histogramme ; la garantie de non-réécriture est vraie mais ne donne pas un pouvoir de prévision. Aucun choix de règle après ces scores ; réserve intacte.
