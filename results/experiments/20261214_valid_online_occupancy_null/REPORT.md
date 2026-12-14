# VALID : les dates de bascule ne battent pas le témoin d’occupation

361 jours de 2021, mêmes experts et supports. Sur 4 096 redistributions par mois et classe TWIN des choix réalisés, en conservant le nombre de jours pour chaque expert et pour le repli :

| Fenêtre de mémoire | Routeur | Témoin médian | P5 / P95 | Tirages au moins aussi bons |
|---|---:|---:|---:|---:|
| 28 j | 57,925 % | 58,221 % | 57,090 / 59,595 % | 73,2 % |
| 56 j | 56,551 % | 57,371 % | 56,263 / 58,487 % | 86,7 % |

TWIN local : 55,997 % ; meilleur expert fixe : 58,791 %. Le témoin préserve l’usage des experts, pas leurs dates exactes ni la longueur des séquences. Il utilise rétrospectivement la répartition sur le mois, donc **ne constitue pas un modèle prédictif**. Le routeur observé peut changer à chaque origine, et son calendrier de bascule n’apporte pas de valeur mesurable avec cette règle. Ce contrôle ne réfute pas les autres règles causales, notamment les déclencheurs par contexte. Mêmes arguments et scripts de base que `20261214_valid_parity_synthetic_unique`; aucun prix ni prévision individuelle et aucune réserve.
