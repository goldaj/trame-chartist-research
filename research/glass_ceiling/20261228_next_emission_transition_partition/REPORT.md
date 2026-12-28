# Alphabet exact de transition · prochaine émission

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/f6071c48f4b97a5104552b0bd489d4f1908cf834/research/glass_ceiling/20261228_next_emission_transition_partition/PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json).

L'oracle émission H+1 a donné +56/+54 prédictions correctes, mais il connaissait l'événement futur. Nous isolons maintenant le contenu mathématique de cet événement, sans prix ni apprentissage.

Soit w le préfixe ouvert de longueur n et x la prochaine variation exprimée en ticks entiers. N(x)=N(w)+x. L'aire de corde signée vérifie C(wx)=C(w)+N(w)−nx. Le signe net ne change qu'à −N, l'aire qu'à (C+N)/n. La médiane change de formule lorsque x traverse une valeur de w ; entre ces valeurs elle est constante, x, ou (x+w_i)/2. Son signe ne change donc qu'à 0 ou −w_i, à moins d'être constant. Inclure également les points d'ordre w_i. Sur chaque intervalle ouvert délimité par ces seuils, l'ensemble des signes est constant ; aux seuils entiers eux-mêmes l'égalité est distincte. Pour les entiers, les candidats floor(r), floor(r)+1 et un entier sous le plus petit floor couvrent toutes ces classes : tout intervalle contenant au moins un entier a un représentant. n=0 et n=1 ne ferment pas. Cela certifie un algorithme exact en arithmétique rationnelle/entière ; l'implémentation JavaScript utilise Number et n'est qualifiée que sur les petits entiers synthétiques ci-dessous, pas sur des entiers arbitrairement grands.

23 738 préfixes distincts, 30 702 couples préfixe-mode légalement ouverts, 2 118 438 évaluations brute-force de x. Tous les ensembles de couples (E, direction) correspondent aux représentants. E0 = pas fermeture ; E1 = fermeture puis MED ; E2 = fermeture puis AREA. Une direction exclusive signifie seulement que dans le préfixe donné, **si** E se produit, la hausse ou non-hausse est imposée. L'événement futur n'est pas connu.

| Âge / mode (0 MED, 1 AREA) | Préfixes | E déterministe | E0/E1/E2 possibles | E0/E1/E2 direction exclusive |
|---|---:|---:|---:|---:|
| 0 / 0 | 1 | 1 | 1 / 0 / 0 | 0 / 0 / 0 |
| 0 / 1 | 1 | 1 | 1 / 0 / 0 | 0 / 0 / 0 |
| 1 / 0 | 7 | 7 | 7 / 0 / 0 | 0 / 0 / 0 |
| 1 / 1 | 7 | 7 | 7 / 0 / 0 | 0 / 0 / 0 |
| 2 / 0 | 49 | 23 | 49 / 6 / 20 | 0 / 6 / 20 |
| 2 / 1 | 49 | 0 | 49 / 49 / 20 | 13 / 18 / 20 |
| 3 / 0 | 325 | 145 | 325 / 30 / 152 | 0 / 30 / 152 |
| 3 / 1 | 209 | 0 | 209 / 209 / 88 | 26 / 84 / 88 |
| 4 / 0 | 2195 | 1003 | 2195 / 186 / 1028 | 3 / 186 / 1028 |
| 4 / 1 | 1011 | 0 | 1011 / 1011 / 446 | 78 / 446 / 446 |
| 5 / 0 | 3105 | 1641 | 3105 / 50 / 1420 | 0 / 50 / 1420 |
| 5 / 1 | 1113 | 0 | 1113 / 1113 / 514 | 158 / 514 / 514 |
| 6 / 0 | 15425 | 9625 | 15425 / 268 / 5618 | 5 / 268 / 5618 |
| 6 / 1 | 4379 | 0 | 4379 / 4379 / 1678 | 460 / 1678 / 1678 |
| 7 / 0 | 2187 | 1050 | 0 / 2187 / 1137 | 0 / 508 / 802 |
| 7 / 1 | 639 | 224 | 0 / 639 / 415 | 0 / 224 / 216 |

Pour MED avant le cap, tous les E1/E2 possibles dans cet ensemble synthétique imposent un côté ; cela est une observation d'ensemble, non un théorème universel. Le cap à âge 7 rend toute fermeture certaine, mais pas le mode suivant : 1 050/2 187 préfixes MED et 224/639 AREA déterminent E tout entier. Exemples exacts du code : préfixe MED [-1,4], E1 impose non-hausse ; préfixe MED [-4,-1,2], E1 impose hausse. Les deux exemples montrent pourquoi le même événement ne peut être interprété sans connaître le préfixe.

La prochaine étape scientifique n'est pas d'apprendre à prédire seulement E=0, fréquent, ni de retuner l'oracle. Elle consiste à distinguer les contraintes déterministes des probabilités de transition estimables à t, et à comparer l'information conditionnelle de l'événement à une prévision directe sur la même information. Cette partition ne fournit aucune probabilité pour les intervalles ; elle ne prédit aucun changement futur. Pas de nouveau backtest ni de promotion. Réserve fermée.
