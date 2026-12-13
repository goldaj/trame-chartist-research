# Les mèches à deux échelles ne battent pas TWIN à J+1

1 826 jours Bitstamp BTC/USD 2017–21 ; 24 bougies H1 closes avant minuit pour tous les bras, 1 706 ajustements à seuil TWIN, repli exact ailleurs. Les contrôles confirment qu'une permutation peut laisser identiques les statistiques H1 mais changer H4, et que la bougie qui se termine à minuit ne change pas les données d'entrée.

| Ajout à TWIN | Précision équilibrée | Brier | Réparées / ajoutées |
|---|---:|---:|---:|
| Aucun | 54,521 % | .247736 | — |
| Mèches et volume, H1 | 54,309 % | .247691 | 45 / 48 |
| Mèches et volume, H4 | 54,131 % | .247818 | 47 / 55 |
| H1+H4 même préfixe | **53,571 %** | .247821 | 62 / 79 |
| H1+H4 décalage circulaire 2 h | 54,597 % | .247767 | 48 / 47 |
| H1+H4 décalage 2 h sans raccord | 53,410 % | .247867 | 60 / 80 |
| H1+H4 sans décalage, même durée 20 h | 53,919 % | .247760 | 64 / 75 |

La fusion prévue perd **0,95 point** face à TWIN (IC apparié mensuel [−2,271 ; +0,333]). Le décalage circulaire semble meilleur, mais introduit un raccord artificiel ; sans ce raccord, l’avantage ne se retrouve pas. Les témoins sans raccord ont même longueur H4 et pas exactement les mêmes dernières bougies : leur comparaison ne mesure pas uniquement la phase. Aucun gain robuste n'apparaît et on ne retient pas le décalage après observation. Ce test oppose des agrégations des mêmes bougies, pas un prix issu d'un autre marché ni de vrais volumes de transactions par niveau.

[Protocole avant analyse](./PROTOCOL.md), [script](./check.py), [résultats et SHA](./metrics.json). `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1 python results/experiments/20261213_d1_wick_shadows_clock_phase/check.py` depuis la racine avec inputs pré-2022 et référence. Aucun accès à la réserve ni publication par date.
