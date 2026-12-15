# WORLD · GBP/USD natif : la grammaire ne transfère pas entre époques aux deux horizons

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json) · [Premier couple 2020 → 2021](../20261215_world_gbpusd_native_target/REPORT.md). Même construction et mêmes hyperparamètres ; panel HistData pré-2022 uniquement.

| Test 2019, BA | Rendements seuls | Grammaire stricte | Premier retour | Différence stricte |
|---|---:|---:|---:|---:|
| H+1, 4 324 heures | 49,960 % | 50,468 % | 50,866 % | +0,507 point |
| J+1, 244 séances-ancre | 51,314 % | 50,108 % | 49,986 % | −1,206 point |

À H+1, le modèle strict corrige 128 décisions et en dégrade 105, avec borne basse mensuelle **+0,027 point** en 2019. Toutefois l’autre époque inversait le signe (**−0,304 point** en 2021). J+1 inverse également le signe (−1,206 aujourd’hui contre +2,147 points en 2021 avec borne basse alors négative). Le témoin premier retour est plus haut en BA horaire mais sa borne est négative et son Brier est plus mauvais que celui des rendements seuls. Aucun avantage stable établi.

Il reste possible que les supports diffèrent : 2 622 heures d’entraînement en 2018 contre 4 089 en 2020 ; 4 324 heures test en 2019 contre 1 989 en 2021. Contrôle utile : comparer à couverture temporelle et longueur d’entraînement appariées, sans assouplir les minutes manquantes.

Sources : [archives publiques HistData 2018](https://www.histdata.com/download-free-forex-historical-data/?/ascii/1-minute-bar-quotes/gbpusd/2018) et [2019](https://www.histdata.com/download-free-forex-historical-data/?/ascii/1-minute-bar-quotes/gbpusd/2019). 372 261 et 372 336 minutes uniques ; 60 doublons identiques écartés en 2019, aucun conflit ; aucune ligne hors année UTC. Rejeu avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_ZIPS`. Ni prix ni cas individuels publiés.
