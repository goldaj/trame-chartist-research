# Bitfinex H+1 : le premier passage ne bat pas le solde sur les mêmes heures

432 tentatives, 329 fenêtres vérifiées, toutes appariées à la cible Bitstamp explicite origine+1 h. Les dates 2019 servent à la qualification ; 220 heures 2020–21 forment le lot exploratoire principal. Sens fixé dans le protocole. Aucun apprentissage.

| Lot, fenêtre arrêtée 5 min avant origine | Heures | CUT local | Premier passage | Solde final |
|---|---:|---:|---:|---:|
| 2019 | 109 | 54,30 % | 43,97 % | 49,48 % |
| 2020 | 104 | 51,49 % | 50,89 % | 56,40 % |
| 2021 | 116 | 46,59 % | 54,32 % | 54,14 % |
| 2020–21 | 220 | 48,66 % | **52,72 %** | **55,45 %** |

Sur le lot principal, les deux bras réparent 61 erreurs, et détériorent respectivement 52 et 46 cas. Le premier − le solde à support complet vaut **−2,73 points**, IC95 % par jours [−8,91 ; +3,27]. Sur les 199 émissions communes avec repli CUT ailleurs, premier **53,18 %** contre **55,45 %** pour le solde ; parmi les 45 sens opposés avec repli, **50,02 %** contre **52,29 %**. À coupure −10 min, l’écart brut s’inverse (52,71 % contre 52,25 %) mais le premier redescend à 48,62 % au masque partagé (contre 52,25 %). La marge d’accès et le masque d’émission changent donc le verdict apparent ; aucun avantage stable de l’ordre des transactions sur le solde n’est démontré.

Avec CUT hors fenêtres 2020–21, les scores globaux sur 43 800 origines sont **55,734 %** et **55,748 %**, contre **55,714 % CUT**. Rien ne confirme 60 %. À J+1, [l’autre pilote](../20261214_d1_bitfinex_four_window_pilot/REPORT.md) montre aussi la nécessité de comparer mêmes dates et mêmes activations. Tester une source plus dense et des temps de publication ou réception observés plutôt qu’inverser ex post le signe ou déplacer le seuil.

[Protocole](PROTOCOL.md) · [Code](h1_bitfinex_first_passage_pilot.py) · [Mesures](metrics.json) · [Primitive de traitement des égalités](../20261214_valid_bitfinex_tied_first_passage/valid_bitfinex_tied_first_passage.py). Après le gel, seule une conversion de type a été ajoutée pour sérialiser le compteur de jours en JSON, sans changement du calcul. Réserve fermée.