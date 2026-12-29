# J+1 · Marge exacte de dommages et besoin en corrections minoritaires

[Protocole avant calcul](DAMAGE_PROTOCOL.md) · [Code](damage.js) · [Agrégats](damage-metrics.json) · [Diagnostic parent](CAPACITY_REPORT.md). Six fenêtres historiques, mêmes effectifs, aucune lecture de données de marché, aucune nouvelle prévision. Trois fixtures synthétiques (seuil exact, compensation, impossibilité), deux calculs identiques (63/58 ms). Aucun nouveau score de simulation comptabilisé. Réserve fermée.

La BA est 50 × [(C0 + R0 − D0)/N0 + (C1 + R1 − D1)/N1]. Le menu accorde toutes les corrections majoritaires et les égalités, sans frais, puis recherche exactement le nombre minimal de corrections minoritaires supplémentaires. Le plafond est un oracle optimiste, pas un modèle. Les dommages hypothétiques sont arrondis au supérieur pour chaque classe parmi les bonnes décisions LAST exposées.

| Fenêtre | LAST % | Plafond sans minorité % | Dommages max sans minorité | Minorités nécessaires si 0 % / 1 % / 5 % / 10 % / 20 % de dommages |
|---|---:|---:|---:|---|
| 2015 | 44,059 | 49,426 | Impossible | 38 / 40 / 47 / 54 / 69 |
| 2016 | 46,932 | 46,932 | Impossible | 41 / 44 / 49 / 56 / 70 |
| 2017 | 53,403 | 69,100 | 39 | 0 / 0 / 0 / 0 / 6 |
| 2018 | 55,632 | 60,502 | 1 | 0 / 3 / 10 / 20 / 40 |
| 2019 | 48,995 | 69,020 | 33 | 0 / 0 / 0 / 0 / 3 |
| 2020–21 | 57,362 | 60,267 | 2 | 0 / 4 / 19 / 37 / 76 |

**2020–21 :** même si les 20 corrections majoritaires étaient toutes prises, le plafond de 60,267 % n'autorise que deux dommages au plus (uniquement deux en classe 1 ; un dans chaque classe donne 59,991 %). Avec 1 % de bons LAST exposés endommagés (3/3), il faut au moins 4 corrections minoritaires ; avec 5 % (11/11) au moins 19 ; avec 10 % (21/21) au moins 37. En 2015–16, même zéro dommage ne suffit pas sans minorité. Les bonnes réponses minoritaires ne peuvent donc pas être traitées comme du bruit à éliminer systématiquement.

| Sélecteur 2020–21 | Dommages 0/1 | Corrections minoritaires observées | Minimum optimiste pour 60 % aux mêmes dommages |
|---|---:|---:|---:|
| EQUAL | 3/29 | 0 | 26 |
| CAL-BEST | 18/67 | 58 | 73 |
| EWA-97 | 6/16 | 6 | 18 |
| EWA-995 | 3/6 | 3 | 7 |
| EWA-97-DELAY7 | 4/15 | 9 | 15 |
| EWA-995-DELAY7 | 2/7 | 5 | 7 |
| WIN-97 | 65/50 | 89 | 106 |
| WIN-97-DELAY7 | 71/51 | 78 | 113 |

Le minimum suppose toutes les corrections majoritaires et une répartition optimale par classe des corrections minoritaires : l'atteindre ne suffit pas nécessairement si les réparations effectives sont mal réparties. Aucun de ces huit sélecteurs n'atteint même ce minimum. À dommages inchangés, le manque est au moins 6 corrections minoritaires pour EWA-97-DELAY7 (9 contre 15), 15 pour CAL-BEST (58 contre 73) et 17 pour WIN-97 (89 contre 106). La prochaine expérience doit tester une information indépendante et mesurer cette marge **sans choisir de règle en regardant les résultats de la fenêtre** ; optimiser le nombre de symboles ou le taux de désaccord seul ne suffit pas. Ni score nominal ni borne indépendante confirmée.
