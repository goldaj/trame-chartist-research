# J+1 — Le parseur de contacts certains ne se transfère pas sur les 89 jours

[Protocole](PROTOCOL.md) 65ba305. Précontrôle UTC et préfixe réussis, **89 jours exactement communs** au [pilote du mot OHLC](../20261212_d1_ohlc_return_to_edge/REPORT.md), trois novembres MONITOR, 59/89/118 jours TRAIN successifs. Les 1 h et 6 h terminales ont respectivement 31 et 59 rétablissements du dernier contact, 65 jours dans l'un ou l'autre.

| Bras apparié | BA | Brier | Corrections / nouvelles erreurs vs TWIN |
|---|---:|---:|---:|
| TWIN | 55,076 % | 0,251636 | — |
| Touches et âge | 50,657 % | 0,250317 | 2 / 6 |
| Dernier état certain | 49,571 % | 0,251117 | 5 / 10 |
| Ambiguïté conservée | 51,843 % | 0,249986 | 7 / 10 |
| Ordre imputé par le corps | 50,732 % | 0,250339 | 7 / 11 |

Dans les 65 jours où le parseur retrouve un dernier côté certain, BA **49,52 % vs TWIN 55,00 %** et ambiguïté conservée 54,52 %. Les 24 autres jours ne le sauvent pas (44,29 % vs TWIN 50,71 %). Pas d'inférence indépendante avec trois mois ; ni classement local ni Brier ne justifient un candidat. Avec repli sur 1 826 jours, 54,283 % vs TWIN 54,521 %. Aucun prix/par-cas ; réserve fermée. `PYTHONPATH=. python /chemin/check.py` depuis racine des archives, mono-CPU.
