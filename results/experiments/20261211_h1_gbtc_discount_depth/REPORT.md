# GBTC H+1 : la profondeur du proxy de décote ne dépasse pas le prix filtré

[Protocole gelé](PROTOCOL.md), 696 heures TRAIN, **492 heures MONITOR sur 82 séances**. Les 43 800 étiquettes CUT concordent avec les clôtures Bitstamp. Inverser les cibles MONITOR laisse les prédictions inchangées. Ce proxy n'est pas la prime GBTC officielle et présume une marge d'au moins trois heures après clôture.

| Bras | Précision équilibrée | Brier | Corrections / nouvelles erreurs |
|---|---:|---:|---:|
| CUT | 53,97 % | 0,24857 | 0 / 0 |
| Accord des deux variantes de profondeur | 53,33 % | 0,24890 | 48 / 51 |
| Prix BTC filtré seul | 53,34 % | 0,24806 | 55 / 58 |
| Profondeur retardée d'une séance | 54,18 % | 0,24668 | 53 / 52 |
| Profondeur reconstruite au spot | 51,97 % | 0,24867 | 52 / 62 |
| Table sans source | 52,97 % | 0,24842 | 61 / 66 |

Différence du candidat contre CUT : **−0,64 point** [−5,11 ; +3,89] par séance. Ni les directions ni les probabilités ne montrent un gain établi face à CUT ou au prix filtré par la même fenêtre. Ne pas retoucher les seuils sur ce petit lot. Pas de changement de repère ; l'ancien indice exact n'est toujours pas récupéré.

Rejouer `PYTHONPATH=. python results/experiments/20261211_h1_gbtc_discount_depth/run.py cache-gbtc.json`, même [donnée GBTC](../20261211_d1_gbtc_quote_basis/REPORT.md) et archive Bitstamp. Aucun prix, résultat par cas ou donnée réservée redistribué.
