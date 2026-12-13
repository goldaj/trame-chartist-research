# WORLD — Tankan : l’inflation anticipée change d’heure relative à partir de mars 2020

Le bloc d’anticipations des entreprises ne doit pas hériter sans contrôle de la date des conditions d’activité. L’[archive Tankan](https://www.boj.or.jp/en/statistics/tk/gaiyo/2016/index.htm) et les éditions originales montrent :

| Édition | Horloge activité (JST) | Horloge moyenne d’inflation (JST) | Date et heure UTC pour l’inflation |
|---|---|---|---|
| Décembre 2019 | 13 déc., 08:50 | **16 déc., 08:50**, [édition séparée](https://www.boj.or.jp/en/statistics/tk/bukka/2016/tkc1912.pdf#page=1) | 15 déc. 23:50 |
| Mars 2020 | 1 avril, 08:50 | **1 avril, 08:50**, [moyennes dans le résumé p. 7](https://www.boj.or.jp/en/statistics/tk/gaiyo/2016/tka2003.pdf#page=7) | 31 mars 23:50 |

Les horaires sont des embargos et non des heures de réception. Reprendre l’heure du [résumé de décembre](https://www.boj.or.jp/en/statistics/tk/gaiyo/2016/tka1912.pdf) aurait injecté les anticipations **72 h trop tôt**. Reporter tout le bloc au lendemain en mars retarderait au contraire les moyennes déjà publiques. [Annonce du changement](https://www.boj.or.jp/en/statistics/outline/notice_2019/not191223a.htm) : le jeu complet de mars a sa propre date du 2 avril. Ne pas transmettre l’horodatage des moyennes à la distribution détaillée des réponses sans attestation distincte. L’heure de coupe suivante vient après l’embargo, avec garde d’arrivée traitée séparément.

## Contrôle de continuité du champ, pas d’une série entière

Pour toutes tailles/industries, les trois valeurs de prix généraux à **1/3/5 ans** dans l’édition de décembre (0,8 / 1,0 / 1,1 %) concordent avec la colonne antérieure du résumé de mars. Les nouvelles moyennes donnent 0,5 / 0,8 / 1,0 %, soit −0,3 / −0,2 / −0,1 point. Vérification parallèle sur les **prix de vente propres** : 0,6 / 1,0 / 1,4 % deviennent 0,2 / 0,9 / 1,4 %, soit −0,4 / −0,1 / 0 point. Ces deux familles ne sont pas interchangeables : les prix généraux sont annuels, les prix de vente en variation par rapport au niveau courant. Les moyennes excluent les réponses sans opinion suivant la méthode de la BoJ ; ne pas coder celles-ci à zéro.

Deux éditions, une comparaison de continuité, aucun backtest. Piste : valider granularité et date séparément pour les familles, avant de calculer pente 5 ans−1 an sur les prix généraux. Ne jamais présenter la pente comme un taux réel souverain à 10 ans, ni utiliser une sortie révisée dans le panel pré-2022.
