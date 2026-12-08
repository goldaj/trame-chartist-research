# D1-568 CESPARENTHESIS — deux premières éditions réintégrables

Le mois de **mai 2019 (+75 000)** était écarté à cause des parenthèses. Celui de **janvier 2021 (+49 000)** l’était parce que le titre parle d’abord du chômage. Pour les deux, l’introduction, la soustraction des niveaux CVS de la Table B-1 et la déclaration du commissaire du même jour concordent.

| Mois | Première parution UTC | Variation au premier tirage | Première origine H1 admissible | Première origine D1 admissible |
|---|---|---:|---|---|
| Mai 2019 | 7 juin, 12 h 30 | +75 000 | 7 juin, 14 h | 8 juin, 0 h |
| Janvier 2021 | 5 février, 13 h 30 | +49 000 | 5 février, 15 h | 6 février, 0 h |

Sources : [bulletin de juin 2019](https://www.bls.gov/news.release/archives/empsit_06072019.htm), [déclaration](https://www.bls.gov/news.release/archives/jec_06072019.pdf#page=1) ; [bulletin de février 2021](https://www.bls.gov/news.release/archives/empsit_02052021.htm), [déclaration](https://www.bls.gov/news.release/archives/jec_02052021.htm). Distinguer les révisions d’avril 2019 (+263 000 → +224 000) et de décembre 2020 (−140 000 → −227 000) du nouveau mois. L’heure de l’embargo n’est pas un horodatage de réception ; le filtre conservateur ajoute une heure puis prend la frontière suivante. Les deux déclarations corroborent la lecture, sans constituer des enquêtes indépendantes.

Six des douze rejets initiaux ont désormais une valeur corroborée avec D1-566 ; restent cinq réémissions ménages à vérifier et une correction CES de mai 2020 toujours écartée. Aucun backtest modifié, ni fit, ni réserve. Deux replays exacts : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar python research/token_grammar/cesparenthesis_d1.py` sur les préfixes CES épinglés. [Protocole](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/cesparenthesis_d1.py).
