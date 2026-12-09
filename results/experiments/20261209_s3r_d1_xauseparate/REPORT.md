# D1-764 · XAUSEPARATE

**L’avantage brut de l’or en variable séparée ne se retrouve pas sur les nouveaux mois.** Sur les 37 jours de [D1-761](../20261209_s3r_d1_xautclose/REPORT.md), BTC et or séparés donnaient 64,41 % contre 51,32 % TWIN, chiffre exploratoire. Nouvelle comparaison sur février 2017, mars 2018, octobre 2019 et juin 2021 : mêmes règles, clôtures 17 UTC et marge 7 h, même miroir bid minute. Aucun jour de l’ancien lot n’est utilisé dans la nouvelle comparaison.

Sur huit fichiers demandés, cinq ont été récupérés ; trois mois TRAIN (avril 2013, octobre 2014, septembre 2015) sont restés inaccessibles dans le budget. Mars 2016 élargit l’apprentissage de **48 à 60 dates**. Quatre nouveaux mois de MONITOR : **46 jours dans 18 semaines** (18 hausses, 28 autres), au-dessus du seuil du pilote. Le tableau est apparié sur ces dates.

| Variante | BA TRAIN 48 dates | BA TRAIN 60 dates |
|---|---:|---:|
| TWIN apparié | 56,944 % | 56,944 % |
| BTC seul, résidu | 53,571 % | 54,563 % |
| Ratio BTC/or | 55,159 % | 54,167 % |
| BTC moins or décalé de 24 h | 49,603 % | 49,603 % |
| BTC et or séparés | 46,230 % | 46,230 % |
| Calendrier seul | 54,365 % | 54,365 % |

Le modèle principal change **22 choix** (8 corrections, 14 dégradations) et cède **10,71 points** à TWIN (IC descriptif hebdomadaire [−34,57 ; +10,00], très large). Sur toutes les 1 826 dates, les dates hors support conservent TWIN : la variante donne **54,165 %** contre **54,521 %**. Cette tranche écarte la promotion du premier chiffre de 64,41 % ; elle ne permet pas de trancher toute utilisation de l’or. Cible BTC/USD inchangée, pas de fusion avec PAXG, réserve 2022–26 fermée, aucun ordre, aucun prix ou résultat individuel republié.

[Protocole avant analyse](PROTOCOL.md), [code](../../../research/token_grammar/xauseparate_d1_764.py), [Brier et empreintes](metrics.json). Deux répliques identiques des métriques et sorties privées. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/xauseparate_d1_764.py <sortie>`.
