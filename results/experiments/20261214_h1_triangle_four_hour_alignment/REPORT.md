# H+1 : 4 h ne fait pas mieux que 1 h sur les mêmes frontières Kraken

BA en entraînant sur 2017–19, uniquement aux limites UTC communes :

| Bras | 2020 (2 189 h) | 2021 (2 186 h) |
|---|---:|---:|
| CUT local | 57,519 % | 56,165 % |
| Dernière heure | 57,604 % | 56,256 % |
| 4 h, de bout en bout | 57,239 % | 56,028 % |
| 4 h, somme des corps | 57,386 % | 56,166 % |

Le modèle à 1 h reste devant les deux agrégations 4 h, mais ses bornes basses de gain sont **−0,187 / −0,275 point** : pas d’avantage établi sur CUT. En entraînant sur 2020 seulement, tous les bras 2021 sont sous CUT, même si 1 h améliore légèrement le Brier. L’écart natif moins synthétique est une colonne redondante incluse de manière identique dans les trois bras : ce n’est pas une source indépendante. Aucun résultat de réserve ; le CUT local à six frontières UTC par jour n’est pas la référence plein horaire.

Rejouer avec ETH/USD, BTC/USD, ETH/XBT Kraken puis l’artefact CUT pré-2022 ; empreintes dans le script. Code et résultats agrégés seuls.
