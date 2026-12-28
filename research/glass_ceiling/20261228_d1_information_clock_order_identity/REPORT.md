# Horloge d'information J+1 : ordre et histogramme

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/50e362e534bb071fd2d166ce8a62749f01ff3e06/research/glass_ceiling/20261228_d1_information_clock_order_identity/PROTOCOL.md). Dictionnaire strict 2012, 512 suites synthétiques de 8 signes avec les deux signes initiaux possibles, 16 384 égalités de produit rationnel exact (BigInt). Toutes premières fermetures calculées par produit exact et par logarithmes coïncident.

| Variante | Première fermeture 4 | Première fermeture 5 | Autres longueurs | Différence contre INFO |
|---|---:|---:|---:|---:|
| INFO | 256 | 256 | 0 | 0 / 512 |
| IID | 352 | 160 | 0 | 96 / 512 |
| REVERSE | 320 | 192 | 0 | 448 / 512 |
| FIXED | 512 | 0 | 0 | 256 / 512 |

**Conclusion structurelle :** le cap8 et minimum2 sont théoriques ; avec ce dictionnaire gelé, INFO n'émet jamais avant4 ni après5. Il ferme à4 sur 256 suites et5 sur 256. Le score cumulatif final dépend seulement des quatre comptes de transition, car `P(mot|précédent)=∏ p_ij^n_ij`. Mais 31 des 74 groupes à comptes et signe initial identiques (356 suites) contiennent deux longueurs de première fermeture ; les groupes à histogramme de lettres seul en contiennent 10 sur18 (476 suites). 

Témoin synthétique : signe initial0, mots 10001000 et 10100000, comptes (4,2,2,0), produits finaux identiques, fermetures4 et5 respectivement. Ainsi l'ordre des préfixes compte réellement, mais il ne produit que deux durées possibles. Les 512 suites couvrent tous les contextes d'une phrase de capacité maximale8 avec ce dictionnaire, donc ce résultat vaut pour toute nouvelle phrase du parser figé (hors avant réception du prochain symbole). Les nombres de suites ne sont pas des fréquences de marché ; aucune probabilité ajustée ni signature complète publiée. Cette qualification n'est pas une nouvelle prévision et n'améliore pas le test J1 négatif. Aucun backtest supplémentaire, réserve fermée.

[Code](run.js) · [Agrégats](metrics.json), `node run.js <CSV tronqué lignes1–3654>`.
