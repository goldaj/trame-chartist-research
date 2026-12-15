# WORLD · USD/JPY : changer l’heure de clôture change 43 % des directions

[Protocole](PROTOCOL.md) · [Code](check.py) · [Empreintes des sources](digests.json) · [Agrégats](metrics.json). Cible USD/JPY bid HistData, TRAIN 2020 et test 2021. Quotidien : deux conventions 16 h New York / 17 h Tokyo, sur exactement les mêmes dates admissibles. Ce ne sont pas des fixings.

| Précision équilibrée | Rendements seuls | + Retour strict | + Premier retour |
|---|---:|---:|---:|
| H+1, 1 384 heures | 51,731 % | 51,803 % | 52,711 % |
| Séance suivante 16 h NY, 206 dates | 50,860 % | 51,833 % | 51,965 % |
| Séance suivante 17 h Tokyo, mêmes dates | 50,501 % | 49,480 % | 48,630 % |

Les deux cibles quotidiennes ont chacune 108 hausses, mais **88/206 directions diffèrent (42,72 %)**. La grammaire stricte améliore nominalement New York (+0,97 point) et dégrade Tokyo (−1,02 point) ; les bornes basses par blocs sont négatives et les deux mesures portent sur des cibles différentes. À H+1, le témoin premier retour progresse de +0,98 point, mais la borne basse vaut −0,54 point et le Brier est moins bon. Aucun transfert stable démontré. Une conclusion au quotidien doit nommer **le moment où la cible se ferme**, pas seulement l’actif et « J+1 ».

[Source publique](https://www.histdata.com/download-free-forex-historical-data/) : deux archives M1, 60 doublons identiques exclus par année, aucun conflit ; 372 140 et 369 333 minutes uniques. Conversion de l’horodatage source EST fixe [selon le fournisseur](https://www.histdata.com/f-a-q/data-files-detailed-specification/), test sans comblement et sans validation de la réception en direct. Rejeu `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_ZIPS digests.json`. Aucun prix, cas, score BTC ou accès réservé.
