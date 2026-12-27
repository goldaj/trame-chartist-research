# Pourquoi les 59,893 % ne constituent pas encore une percée

[Protocole préalable](PROTOCOL.md), `ca35aa5af389ddc7e383cc697db7b5365b3aa453`. Même routeur COUNTSTATE calibré en 2019, mêmes experts FIXED/REFIT, mêmes 731 cibles 2020/21. Score 59,8933103958 % et 72 décisions changées reproduits (`ab1da4fa`). 70 sous-groupes descriptifs sans réajustement, 6 bootstrap. 

| Menu / période | COUNT BA | Route BA | Delta BA | R classe 0/1 | H classe 0/1 | Exactitude brute COUNT / route |
|---|---:|---:|---:|---:|---:|---:|
| FIXED ALL | 59,011 % | 58,824 % | -0,187 pp | 18/0 | 0/23 | 58,276 / 57,592 % |
| FIXED 2020 | 59,829 % | 58,800 % | -1,029 pp | 7/0 | 0/14 | 58,197 / 56,284 % |
| FIXED 2021 | 58,478 % | 59,131 % | 0,653 pp | 11/0 | 0/9 | 58,356 / 58,904 % |
| REFIT ALL | 59,011 % | 59,893 % | 0,883 pp | 36/0 | 0/36 | 58,276 / 58,276 % |
| REFIT 2020 | 59,829 % | 58,950 % | -0,879 pp | 14/0 | 0/23 | 58,197 / 55,738 % |
| REFIT 2021 | 58,478 % | 61,128 % | 2,651 pp | 22/0 | 0/13 | 58,356 / 60,822 % |

**Point déterminant : aucun nouveau token juste en nombre brut sur les 731 dates REFIT.** 36 baisses correctement réparées, 36 hausses dégradées. L'exactitude ordinaire est exactement 58,276 % pour les deux. La BA augmente de +0,883 point parce que les classes 333 baisses et 398 hausses ont chacune un poids de 50 % : rappel baisses passe de 67,267 % à 78,078 %, rappel hausses de 50,754 % à 41,709 %. C'est une redistribution d'erreurs, pas un accroissement du nombre total de bonnes prévisions. Le gain BA reste mathématiquement réel sous l'objectif équilibré, mais il ne répond pas à lui seul au souhait de prédire plus de tokens correctement.

L'année 2020 se dégrade (58,950 % vs59,829), 2021 améliore (61,128 % vs58,478). La classe minoritaire, la direction et la composition des périodes comptent. Les huit trimestres ont des contrastes REFIT 2020Q1 -0,557 pp, 2020Q2 -4,534 pp, 2020Q3 -1,209 pp, 2020Q4 2,188 pp, 2021Q1 0,500 pp, 2021Q2 4,561 pp, 2021Q3 0,854 pp, 2021Q4 4,348 pp. Les 24 omissions mensuelles gardent un delta BA nominal positif (route 58,899 à 60,791 %, 10/24 dépassent 60 %), mais ne constituent pas 24 tests indépendants. Aucun choix de mois ni sélection par trimestre.

| Blocs | Borne delta REFIT vs COUNT | Borne absolue route |
|---|---:|---:|
| 7 j | -0,706 pp | 57,162 % |
| 30 j | -0,815 pp | 57,005 % |
| 90 j | -0,888 pp | 57,222 % |

Toutes les bornes restent sous zéro pour le gain et sous 60 % pour la BA absolue. Variantes FIXED encore inférieures au seuil ; pas de transfert multi-actifs confirmé dans `d5b6ff22`. Les données sont historiques et déjà examinées, bornes descriptives non corrigées. L'objectif 60 % indépendant reste intact. Une future recherche devrait distinguer gain équilibré et **réparations nettes sans sacrifier autant une classe**, documenter les deux métriques ; ne pas retuner ce routeur.

[Code](run.py), [agrégats](metrics.json), deux sorties strictement identiques SHA-256 `bd491407297e3227781b7a8ffdfb01ce329a997644f887a69eb8b0da82c1ddd3`. Quatre fits experts et un routeur CAL répliqués, aucune prédiction par origine, aucun poids, prix ni ordre publié. Réserve 2022–26 fermée.
