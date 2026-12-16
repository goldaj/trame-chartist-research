# H+1 — La concentration aide l’amplitude, mais dégrade le sens appliquée à CUT
Sur deux lots de **17 519 heures**, apprentissage initial en 2017, correction par mémoire des résidus. Comparaison exacte aux mêmes décisions de CUT :

| Bras en ligne | 2018–19 | 2020–21 |
|---|---:|---:|
| CUT inchangé | **57,27 %** | **55,31 %** |
| Ratio d'échelle et côté CUT | 57,00 % | 55,09 % |
| + concentration récente | 57,12 % | 54,81 % |
| + concentration décalée de 24 h | 57,00 % | 55,09 % |
| + concentration décalée d'une semaine | 57,05 % | 55,10 % |

La concentration récente change **923** puis **1 411** prévisions, avec **451/472** et **675/736** corrections/nouvelles erreurs. L'écart vs CUT est −0,15 et −0,49 point ; en 2020–21, l'intervalle descriptif par blocs va de **−0,92 à −0,05 point**. Le Brier directionnel n'améliore CUT sur aucun de ces deux lots. La version figée fait également moins bien. On conserve donc la concentration pour l'amplitude, pas comme correcteur direct de sens à partir de ces résultats. Aucun ajustement de seuil après observation, aucune réserve lue.

[Protocole avant calcul](PROTOCOL.md) · [Code](check.py) · [Résultats et contrôles](results.json).
