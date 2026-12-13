# WORLD — Gilts indexés : deux références RPI différentes pour des échéances voisines

Le [rapport trimestriel DMO de 2021](https://dmo.gov.uk/media/cdgosyfh/jul-sep-2021.pdf#page=8) affiche, au règlement du 1er octobre 2021 :

| Gilt | Structure | Calcul vérifié | Ratio affiché |
|---|---|---:|---:|
| 4⅛ % 2030 • GB0008932666 | Ancienne, 8 mois | 294,6 / 135,1 | 2,18061 |
| 0⅛ % 2031 • GB00BNNGP551 | Nouvelle, 3 mois | 305,5 / 293,60323 | 1,04052 |

Les dénominateurs sont les bases propres aux titres ([DMO méthode et ancien exemple](https://www.dmo.gov.uk/media/0ltegugd/igcalc.pdf#page=2), [base du 2031](https://www.dmo.gov.uk/media/yf2fyxfz/infmemadd010425_2.pdf#page=30)). Les numérateurs recoupent les tableaux d'époque de l'ONS ([janvier dans l’édition de mai](https://www.ons.gov.uk/economy/inflationandpriceindices/bulletins/consumerpriceinflation/may2021/pdf#page=33), [juillet](https://www.ons.gov.uk/economy/inflationandpriceindices/bulletins/consumerpriceinflation/july2021/pdf#page=37)). Le rapprochement porte sur le coefficient publié à cette date, pas sur un coupon ancien réglé le 1er octobre. Sur le 2030, réutiliser le numérateur de juillet donnerait **2,26129**, soit **+3,70 %** d'erreur relative avant même de parler de rendement.

Pour TRAME : identifier chaque titre et sa règle d’indexation, ne pas déduire une pente de taux réels de ratios d’indexation hétérogènes. Une différence de ces ratios n’est ni un rendement ni un écart d’inflation anticipée. L’heure de disponibilité des prix et les conventions de rendement historiques restent à documenter. [Protocole](PROTOCOL.md) · Deux divisions et arrondi à cinq décimales. Aucun score BTC ni réserve.