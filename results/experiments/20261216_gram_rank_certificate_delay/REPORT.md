# GRAM — Le rang final d’une barre se certifie souvent tard

Sur **6 561 trajectoires entières** et **73 812 couples préfixe–position distincts**, les bornes calculées atteignent exactement les valeurs extrêmes obtenues par énumération. Aucun rang certifié n’a nécessité de correction.

| Barres observées sur 8 | Signes « haut » certifiés parmi les futurs hauts déjà vus | Statuts pas encore résolus, toutes barres vues |
|---:|---:|---:|
| 4 | 0 / 2 364 | 8 748 / 26 244 (33,3 %) |
| 6 | 0 / 3 546 | 6 642 / 39 366 (16,9 %) |
| 7 | 1 365 / 4 137 (33,0 %) | 4 284 / 45 927 (9,3 %) |
| 8 | 4 728 / 4 728 | 0 / 52 488 |

Le témoin qui classe trop tôt, en ignorant les barres encore attendues, doit corriger **1 512 / 45 927** statuts à l’avant-dernière barre (3,3 % de toutes les barres vues). Ce faible taux agrégé masque le fait que **67,0 % des vraies barres hautes déjà vues** ne sont pas encore certifiables. La règle peut dire « pas haut » tôt bien plus souvent que « haut ».

Avec un nombre de barres fixé, une valeur strictement au-dessus du troisième rang équivaut à un compte final d’au plus deux valeurs supérieures ou égales. Tant que les deux issues sont réalisables, un token en direct peut publier « en attente », ou changer d’alphabet pour utiliser un rang de préfixe qui ne prétend pas être le rang final. Une barre absente ne vaut pas zéro. Sur la grammaire de précédence D1, cela justifie le calcul des marqueurs de haut rang **après** la clôture avant de comparer ±1 h. Les chiffres ci-dessus ne sont pas des taux observés sur BTC.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](results.json) · [Application D1](../20261216_d1_volume_range_precedence/REPORT.md). Rejouer avec `python check.py`.
