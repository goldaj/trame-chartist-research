# D1 · Effacer les retours ne bat pas TWIN

[Protocole avant fit](PROTOCOL.md) · [Code](check.py). **1 826 jours** Bitstamp BTC/USD, mêmes origines et clôtures cible UTC, uniquement historique pré-2022. Le test de collision réussit ; le témoin conserve les paliers, leur histogramme et les deux extrémités, en inversant l'ordre intérieur. Il change les champs pour 1 639 jours sur 1 826 (89,8 %). Au moins une boucle se ferme sur 1 820 jours : à 25 points de base, sa simple présence est presque constante.

| Bras | Précision équilibrée | Brier | Réparations / erreurs ajoutées | Écart vs TWIN, IC 95 % par blocs |
|---|---:|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — | — |
| Boucles dans l’ordre réel | 52,307 % | 0,248202 | 93 / 139 | −3,99 à −0,53 pts |
| Même histogramme, intérieur inversé | 51,816 % | 0,248800 | 151 / 203 | −4,43 à −1,10 pts |

Le véritable ordre fait moins mal en score ponctuel que l'inversion, mais les deux dégradent TWIN. La comparaison directe des deux n'a pas d'intervalle testé ici. Les tests de préfixe et de clôture UTC sont passés, la référence est reconstruite et les empreintes vérifiées. Ne pas promouvoir cette grammaire ni choisir une largeur après coup. Pas de donnée brute, d'ordre, ni d'accès à la réserve.
