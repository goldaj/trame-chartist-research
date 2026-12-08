# D1-365 · FEDSHEETMIX : deux hausses d’actifs, deux compositions différentes

Les sept postes ont été extraits des quatorze tables 5 d’époque, sur le [bilan H.4.1 de la Fed](https://www.federalreserve.gov/releases/h41/). Treasuries, titres d’agences et MBS reconstituent le poste des titres détenus à la tolérance d’arrondi fixée. Les variations des actifs sont décomposées en postes non redondants.

| Part de la variation des actifs | Mars–avril 2020 | Septembre 2021 |
|---|---:|---:|
| Variation totale des actifs | +56,92 % | +1,18 % |
| Titres détenus | 70,48 % | 123,47 % |
| Prêts | 5,10 % | −13,54 % |
| Swaps de liquidité | 18,18 % | <0,01 % |
| Résiduel | 6,25 % | −9,93 % |

Un poste peut expliquer plus de 100 % de la hausse lorsque d’autres baissent. Au printemps 2020, malgré leur hausse en montant, les titres détenus perdent 7,59 points de part dans le bilan, tandis que les swaps gagnent 6,59 points. En septembre 2021, la part des titres augmente de 0,35 point et celle des swaps est stable. Ces deux fenêtres ne permettent pas d’en déduire une causalité BTC ou un régime général. Le filtre reste J+2 UTC après date de publication ; aucune heure de disponibilité attestée et aucun modèle.

[Protocole](PROTOCOL.md), [code](../../../research/s3r_d1/fedsheetmix_d1_365.py), [agrégats et empreintes](metrics.json). Deux répliques identiques ; somme, troncature et mauvais mercredi contrôlés. `PYTHONPATH=$PWD python research/s3r_d1/fedsheetmix_d1_365.py`. Sources mises en cache par D1-346/357/359, aucune valeur brute republiée, réserve fermée.
