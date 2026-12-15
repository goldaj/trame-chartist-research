# VALID : la fraîcheur seule ne répare pas le routeur quotidien

Les sorties du [routeur à huit désaccords](../20261215_valid_d1_disagreement_clock_router/REPORT.md) sont reproduites exactement. On inspecte uniquement les vraies bascules, puis on essaye un repli vers TWIN au-delà de 60 jours pour la plus vieille observation de la file du gagnant. Ceci ne remplace ni les experts ni le seuil.

| Année | Âge médian (P10–P90) des preuves | Bascules >60 j : bonnes / mauvaises | Bascules ≤60 j : bonnes / mauvaises | TWIN | Routeur sans filtre → avec filtre |
|---|---:|---:|---:|---:|---:|
| 2019 | 56 j (21–67) | 4 / 3 | 6 / 9 | 52,50 % | 51,92 → 51,65 % |
| 2020 | 97 j (61–125) | 25 / 12 | 2 / 2 | 56,65 % | 60,075 → 56,65 % |
| 2021 | 65 j (56–98) | 5 / 11 | 1 / 8 | 55,70 % | 52,13 → 53,79 % |

En 2020, **tout** le surplus directionnel provenait des bascules aux preuves de plus de 60 jours (+3,42 points). En 2021, les anciennes preuves expliquent −1,66 point, **les fraîches −1,91** : la perte n’est donc pas due seulement à l’âge. Dans les cinq bascules de 2021 où la plus vieille preuve datait du modèle de l’année précédente, cinq sont mauvaises. Ce petit groupe fait partie du calcul d’âge, on ne l’additionne pas à la perte totale.

Dans chacune des années, 512/512 tirages appariés par mois et sens TWIN égalent ou dépassent le masque d’âge au même budget. En 2020 et 2021 la médiane des témoins reproduit son score : ce contrôle conditionne où et combien de bascules surviennent, et ne fournit pas de preuve que l’âge discrimine à l’intérieur des groupes. Même avec le filtre, 2021 reste inférieur à TWIN (IC apparié [−3,06 ; −0,82] points). **Éviter de régler la durée sur ce lot** : il faut une information qui reconnaît le changement de régime, pas simplement couper les preuves les plus anciennes.

[Protocole](PROTOCOL.md), [code de replay](check.py), [métriques](metrics.json). Même commande, entrées et dépendances que le replay du routeur ; seuil d’âge 60 jours fixe. Une cohorte exploratoire historique, pas de sortie par cas ni de réserve ouverte.
