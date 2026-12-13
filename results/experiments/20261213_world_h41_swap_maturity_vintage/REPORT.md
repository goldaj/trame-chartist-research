# WORLD — H.4.1 : échéances des swaps de liquidité en dollars

## Qualification de source, sans backtest
Question : le profil des échéances de swaps de la Fed décrit-il un état du financement mondial que le seul encours et la variation du bilan masquent ? Relecture de deux éditions consécutives du bilan au voisinage du pic de 2020, et d'une édition fériée pour contrôler la date. Échantillon de vérification de représentation, pas une sélection d'événements pour évaluer BTC. Aucune réserve 2022–2026 consultée.

| Mesure (M$) | 27 mai 2020 | 3 juin 2020 |
|---|---:|---:|
| Total comptable des swaps | 448 946 | 446 945 |
| Échéance restante ≤15 jours (tableau 2) | 126 741 | 231 608 |
| Part ≤15 jours | 28,231 % | 51,820 % |
| Taux de variation du total | | −0,446 % |

À encours presque stable, la part courte augmente de **23,59 points**. C'est un changement de maturité restante, pas une preuve de demande ou de remboursement imminent : le vieillissement mécanique seul peut déplacer les contrats. Le total publié prime sur la somme des colonnes arrondies (écart d'un million le 3 juin). Ne pas mélanger le tableau 2, photographie du mercredi, avec la moyenne hebdomadaire du tableau 1.

## Horloge
Les chiffres sont connus au plus tôt à l'heure annoncée sur l'édition, non à la date d'observation : 28 mai et 4 juin à 16h30 New York (20h30 UTC). Thanksgiving : date de mesure 25 novembre, édition du vendredi 27 datée et annoncée à 16h30 New York (21h30 UTC). Le décalage d'un calendrier naïf « jeudi 16h30 » est alors 24 h. Ces horaires sont des heures de publication annoncées, pas des traces de réception. Une jointure prudente à H+1 avec garde d'une heure donne respectivement 22h UTC et 23h UTC comme premières origines entières admissibles. Ne pas supposer que la source soit la première diffusion : certains résultats d'opérations sont publics individuellement plus tôt.

## Filtre avant test BTC
Reconstituer les éditions initiales pré-2022, conserver la date d'observation, l'heure de publication, la date de capture et la couverture. Geler sur TRAIN un témoin encours seul, un témoin calendrier/âge, la fraction à échéance courte et un témoin distinct de vieillissement à partir des opérations déjà publiques, plus un bras retardé d'une édition. Pour isoler la composition, comparer sur les mêmes origines et laisser 2020 entier hors ajustement lors du diagnostic de transférabilité. Si seule 2020 fournit une variation utilisable, qualifier le signal comme indicateur historique de crise, pas comme prédicteur général. Pas d'entraînement dans ce cycle.

Sources primaires : [28 mai](https://www.federalreserve.gov/releases/h41/20200528/h41.htm), [4 juin](https://www.federalreserve.gov/releases/h41/20200604/), [27 novembre](https://www.federalreserve.gov/releases/h41/20201127/), [calendrier de novembre 2020](https://www.federalreserve.gov/newsevents/2020-november.htm).
