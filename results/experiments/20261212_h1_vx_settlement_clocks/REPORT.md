# H+1 : trois horloges distinctes pour le règlement des futures VIX

**Qualification documentaire, sans prix ni score.** VX désigne le contrat future de volatilité CFE ; il n’est ni le VIX cash, ni le S&P 500 spot, ni le marché Hyperliquid. Le règlement quotidien, la fin de session et la disponibilité d’un fichier n’ont pas la même heure.

| Événement | Heure Chicago | Heure UTC |
|---|---:|---:|
| Référence ordinaire avant le 26 octobre 2020, exemple le 23 oct. | 15:15 | 20:15 |
| Référence dès le 26 octobre 2020, exemple le 26 oct. | 15:00 | 20:00 |
| Même règle après retour à l’heure d’hiver, exemple 2 nov. 2020 | 15:00 | 21:00 |
| Vendredi après Thanksgiving, exemple 26 nov. 2021 | 12:00 | 18:00 |

[L’avis CFE d’octobre 2020](https://cdn.cboe.com/resources/release_notes/2020/Update-Adjustment-of-Daily-Marking-and-Settlement-Price-Ref-Time-for-Prop-Index-Prods-.pdf) fixe l’heure du calcul ; le desk doit ensuite confirmer les valeurs pour publication. [L’avis de décembre 2021](https://cdn.cboe.com/resources/release_notes/2021/CFE-to-Update-Post-Settlement-Trading-Session-Hours-and-Adjust-Pre-Open-Sequence-for-TAS-and-non-TAS-Contracts.pdf) confirme que la méthode de diffusion VX/VXM ne change pas avec l’extension de la session après le règlement. Pour le 25 novembre 2021, [l’avis férié](https://cdn.cboe.com/resources/schedule_update/2021/CFE-Modified-Trading-Hours-for-Thanksgiving-Holiday-2021.pdf) applique aux transactions de la session fériée le règlement du **26 novembre** ; il serait anticipatif de l’affecter au jeudi. [Règle CFE sur les séances courtes](https://cdn.cboe.com/resources/regulation/rule_filings/pending/2021/21-028-VX-VXM-and-AMERIBOR-Trading-Hours.pdf). La page actuelle des [statistiques quotidiennes](https://www.cboe.com/markets/us/futures/market-statistics/daily/futures) annonce une disponibilité vers 10:00 Chicago le **jour de trading suivant**, distincte de la diffusion du prix seul. Cette règle actuelle ne suffit pas à dater le fichier historique.

La [méthode annoncée pour janvier 2021](https://cdn.cboe.com/resources/release_notes/2020/CFE-Announces-Use-of-Volume-Weighted-Average-Price-VWAP-Calculation-for-VIX-Futures-Daily-Settlement-Price.pdf) change le premier niveau de calcul : moyenne pondérée des exécutions admissibles des 60 dernières secondes, avec taille VXM pondérée ; le règlement VXM de la même échéance reste le même que VX, pas un deuxième signal. Dans une future grammaire de pente entre deux échéances mensuelles, épingler leur identité, ignorer le règlement final du contrat expirant et ne pas lire l’intérêt ouvert ou le volume depuis l’heure du calcul. Pas de preuve d’arrivée minute par minute ; aucune réserve ouverte.
