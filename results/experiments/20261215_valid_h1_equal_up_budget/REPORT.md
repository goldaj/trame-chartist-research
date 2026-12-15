# VALID · Le plafond horaire ne dépend pas d'un biais haussier

En conservant exactement le nombre de hausses prédites par CUT **chaque jour UTC**, le trio min15/min5/only_h1 donne encore un plafond rétrospectif de **68,68 % en 2020 et 65,46 % en 2021**. L'oracle choisit librement, heure par heure, mais connaît les réponses. Ce n'est pas un sélecteur causal et la conservation des hausses n'est pas une nouvelle règle de sélection. Les 60 % restent non atteints en prévision.

| H+1 | 2020, 8 760 h | 2021, 8 759 h |
|---|---:|---:|
| CUT | 56,82 % | 53,81 % |
| Sans contrainte de proportion | 76,08 % | 72,55 % |
| Nombre de hausses annuel identique | 75,15 % | 72,43 % |
| Nombre de hausses mensuel identique | 74,26 % | 71,54 % |
| Nombre de hausses quotidien identique | 68,68 % | 65,46 % |
| Paires de corrections possibles à proportion quotidienne fixe | 519 | 510 |
| Minimum théorique pour 60 %, zéro dommage | 140 paires (280 corrections) | 271 paires (542 corrections) |

Le besoin passe donc de 27,0 % à 53,1 % des paires quotidiennes disponibles entre les deux années. Ce sont des nombres minimaux lorsque les deux corrections d'une paire sont certaines. Le témoin quotidien par permutation donne [67,38 ; 68,46] % en 2020 et [64,71 ; 65,57] % en 2021 (quantiles 5–95 %, 128 permutations à densité d'erreurs CUT conservée par mois et côté). La concentration au-delà d'un témoin sans dépendance temporelle ne se reproduit pas en 2021. Comparer les futurs sélecteurs à fréquence haussière appariée peut isoler la qualité des corrections de leur simple propension directionnelle; ne pas imposer des paires en production.

Règle exacte : une paire réparation/réparation ajoute les poids d'une hausse et d'une baisse, une paire réparation/dommage s'annule, et deux dommages coûtent la somme. L'appariement des réparations entre les deux directions jusqu'au minimum de leurs effectifs est optimal par bloc. 7 168 vérifications exhaustives à 4 origines. [Protocole](PROTOCOL.md) gelé au commit `353b75017f12c356acb865eab471978616b853e1`. Rejeu : `python check.py <prédictions-CENSOR-épinglées.npz>`; [résultats agrégés](metrics.json), [code](check.py). Réserve fermée.