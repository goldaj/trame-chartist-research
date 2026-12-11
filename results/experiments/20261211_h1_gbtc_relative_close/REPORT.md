# GBTC H+1 : le rendement relatif synchronisé ne bat pas CUT

[Pilote sans fit gelé avant calcul](PROTOCOL.md). Rendements relatifs GBTC–BTC avec référence BTC à 16 h New York ; 6 origines horaires par lendemain de séance, marge théorique d'au moins 3 h, jours ambigus exclus, décalage d'une séance en témoin. **4 416 heures, 736 séances**. La clôture officiellement disponible de l'archive de marché n'est pas attestée à chaque date ; cette donnée est un proxy, pas une prime.

| Bras | Précision équilibrée | Corrections / nouvelles erreurs |
|---|---:|---:|
| CUT | 55,87 % | 0 / 0 |
| Excès GBTC/BTC | 51,38 % | 619 / 819 |
| GBTC seul | 49,36 % | 827 / 1 118 |
| BTC seul | 50,47 % | 689 / 934 |
| Excès de la séance précédente | 52,98 % | 612 / 741 |

Candidat **−4,49 points** contre CUT, intervalle descriptif à 95 % par séance [−6,02 ; −2,80]. Inférieur à CUT chacune des années 2019, 2020, 2021 et sous le témoin retardé au total. Ne pas modifier le repère ni retoucher ce seuil sur ces séances. La prime réelle du fonds demeure une autre hypothèse exigeant son historique d'époque.

Rejeu `PYTHONPATH=. python results/experiments/20261211_h1_gbtc_relative_close/run.py cache-gbtc.json`, même [donnée GBTC épinglée](../20261211_d1_gbtc_quote_basis/REPORT.md) et entrée BTC horaire. Aucun prix ou résultat par cas, archive réservée intacte.
