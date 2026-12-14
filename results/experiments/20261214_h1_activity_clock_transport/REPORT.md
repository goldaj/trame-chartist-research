# H1 — changer d'horloge ne sauve pas ce transfert 2016→2021

Trois descripteurs de prix et un modèle logistique fixé avant test. **8 732 heures** TRAIN 2016 et **8 753 heures** MONITOR 2021 communes, 49 et 4 exclusions pour activité insuffisante. Tous les labels MONITOR coïncident exactement avec CUT, embargo t−1h.

| Représentation | Précision équilibrée 2021 | Brier | Décisions différentes du témoin UTC |
|---|---:|---:|---:|
| CUT local | 53,805 % | 0,248235 | — |
| Douze minutes UTC | 49,989 % | 0,250132 | 0 |
| Douze minutes actives | 49,504 % | 0,250032 | 982 |
| Intervalle de durée appariée | 50,015 % | 0,250191 | 22 |
| Âge et activité seuls | 49,977 % | 0,250347 | 3 |

Le changement de grille modifie de nombreuses décisions mais pas dans la bonne direction : actif moins UTC **−0,485 point**, IC95 par jour [−1,214 ; +0,171]. Le Brier légèrement meilleur du bras actif par rapport à UTC ne compense pas cet écart de sens et reste moins bon que CUT. Ce résultat n'annule pas la distinction entre minute active, minute plate et volume déclaré nul ; il exclut seulement cette tête et ces champs comme solution au transfert. Pas d'ajustement à MONITOR.

Reproduction : `python h1_activity_clock_transport.py` depuis la racine des sorties gelées (NumPy, scikit-learn, CSV Bitstamp et empreintes préspécifiées). Prix non publiés, réserve fermée.
