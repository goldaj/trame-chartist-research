# Transfert horaire de la grammaire induite MDL

Protocole préalable [1cfe22f](https://github.com/goldaj/trame-chartist-research/commit/1cfe22ff28bbe3fe484d71ae8446147835a18534). 8728 TRAIN 2018 / 2864 TEST 2019, mêmes 31 heures d'historique disponibles, 16 SHA natifs Bitstamp et grilles validés. Six modèles sans retune, double rejeu identique, fixture règle utile/null et KT : PASS. 

| Bras | Feuilles | BA % | NLL nats | Borne basse Δ LAST pp | Basculements | Réparations / dommages |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 2 | 55.975 | 0.68595 | 0.000 | 0 | 0/0 |
| MDL-8 | 4 | 55.975 | 0.68563 | 0.000 | 0 | 0/0 |
| MDL-12 | 4 | 55.768 | 0.68543 | -1.231 | 417 | 200/217 |
| MDL-LAST-FORCED | 4 | 55.768 | 0.68543 | -1.231 | 417 | 200/217 |
| NO-PENALTY-12 | 7 | 55.768 | 0.68488 | -1.231 | 417 | 200/217 |
| ONE-SPLIT-12 | 2 | 55.975 | 0.68595 | 0.000 | 0 | 0/0 |

Contrairement à J+1, l'arbre MDL-8 scinde réellement le vocabulaire en quatre feuilles, mais prédit **exactement LAST 55,975 %**. NLL0,68563 contre0,68595, différence seulement descriptive. L'ensemble de 12 bits sélectionne quatre feuilles (de même structure si LAST forcée) : 417 bascules, 200 bonnes/217 mauvaises, BA55,768 %, borne−1,231 point. Le témoin sans coût additionnel KT a 7 feuilles, NLL un peu meilleure (0,68488), mais mêmes BA et comptes de bascules que MDL-12 ; ces agrégats seuls ne prouvent pas l'identité exacte des vecteurs. La structure et la vraisemblance ne sont pas l'objectif directionnel. Pas de nouveau seuil, CUT non apparié, réserve fermée, aucune promotion. 

Reproduction `python runner.py <2018 Q1/Q2> <2018 Q3> <2018 Q4> <2019 quatre mois>`.
