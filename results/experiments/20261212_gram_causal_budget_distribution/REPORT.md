# Apparier la distribution de longueurs sans regarder le futur

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). 4 096 mots équiprobables par état préalable (fermeture tous les 1 ou 2 changements), tirages auxiliaires dénombrés exactement. Un tirage **indépendant du mot courant** permet de copier la distribution du nombre de segments K dans chaque état : distance de variation totale **0** dans les deux. Un seul budget fixe par état donne des distances **0,774 / 0,613**. La fixture mesure ici un compte de segments, pas toute la distribution des durées réelles.

| État connu avant la fenêtre | Même K réalisé : budget fixe | Même K réalisé : tirage causal |
|---|---:|---:|
| Un changement par fermeture | 22,56 % | 16,82 % |
| Deux changements par fermeture | 38,67 % | 32,23 % |

Un témoin peut être meilleur sur le **budget global** et pire sur la concordance **fenêtre par fenêtre**. Réclamer les deux ferait chercher à copier la trajectoire après coup. À tirage fixé, la mutation des signes futurs ne peut pas déplacer les frontières du témoin : elles ne dépendent que de K tiré avant le mot. Même avec le meilleur décodeur descriptif, exactitude du signe 7 : **50 %** pour le tirage causal et le budget fixe, **65,625 %** pour l'appariement rétrospectif invalide, dans chaque état.

Application future à TRAME : ajuster les distributions uniquement dans TRAIN, choisir l'état avant d'émettre la première frontière, utiliser un tirage indépendant et rapporter l'écart de durée et de nombre sur MONITOR sans réajuster l'étalon. Une égalité des comptes globaux ne suffit pas à contrôler tous les effets de durée. Rejeu `python check.py`, fractions exactes. Aucun score BTC ni réserve.