# H+1 — la frontière BTC/ETH robuste ne se ferme que dix fois

Dans **7 942 origines** appariées en 2021, le chemin traité comme atomique émet **2 351** fois. En exigeant un même premier passage pour tout ordre intra-créneau compatible avec les mouvements quantifiés BTC et ETH, il reste **10** émissions, dont **7** touchent une erreur CUT. **2 341** émissions atomiques sont sur une origine ambiguë ; ces émissions sont possibles par convention atomique, pas une preuve d’ordre observé. Au total 7 845 origines sont ambiguës et 87 restent silencieuses sous tous les ordres. Aucun changement de signe/date entre le modèle atomique et le certificat sur les dix origines certifiées.

| Bras | Précision équilibrée locale | Globale avec CUT ailleurs | Réparations / dégâts |
|---|---:|---:|---:|
| CUT | 53,674 % | 55,714 % | — |
| Signe certifié | 53,712 % | 55,721 % | 4 / 1 |
| Atomique sur son propre masque | 52,990 % | 55,592 % | 546 / 601 |
| Dernier signe BTC, masque certifié | 53,699 % | 55,719 % | 5 / 3 |

Le petit écart certifié est **non confirmé** (IC95 % par jours du delta local [−0,013 ; +0,090] point). Avec repli global, même réparer parfaitement les sept erreurs certifiées plafonne à **55,730 %**. Le masque atomique reste sous CUT et son plafond théorique est **58,210 %**. On ne peut pas obtenir plus de signal en décrétant un ordre que les clôtures ne mesurent pas.

Fixture du cas ambigu et du cas à un seul mouvement par créneau validées. Binance H1 clôturé (SHA-256 fournisseur), seuil de quantification 10 pb, six variations consécutives, juillet absent et non rempli. La dernière clôture est en retrait d’une heure entière par rapport à l’origine. Aucun accès à la réserve ni données individuelles exportées. Rejeu : `python btc_eth_certified_area.py exotic54/private_predictions.npz crossvenue02 triangle864_sources`.
