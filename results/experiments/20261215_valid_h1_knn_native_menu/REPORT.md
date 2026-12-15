# VALID H1 : les analogues élargissent l’oracle, pas grâce à l’ordre exact des formes

Sur les mêmes **17 520 heures de 2020–21**, l’oracle CUT + décodeur linéaire de récurrence atteint **56,10 %**. Ajouter un troisième expert fait monter ce plafond :

| Expert ajouté | Score autonome | Corrections nouvelles accessibles | Oracle avec cet expert | Témoin : médiane des points ajoutés |
|---|---:|---:|---:|---:|
| 24 voisins, récurrence alignée | 54,23 % | 1 447 | 64,35 % | +7,78 |
| 24 voisins, demi-journée décalée | 54,24 % | 1 458 | 64,41 % | +7,87 |
| 24 voisins, rendements agrégés | 54,41 % | 1 457 | 64,41 % | +7,79 |

CUT seul : **55,31 %**. Le premier expert dépasse 511/512 témoins de bascules au même budget (comparaisons exploratoires), mais les deux variantes dépassent aussi leurs témoins et corrigent autant d’erreurs. Rien ne privilégie donc la géométrie alignée. L’oracle des cinq sorties atteint **73,73 %** ; les trois décodeurs à voisins ont 673, 674 et 683 réparations uniques dans ce menu, sans les compter comme trois familles indépendantes. Les décodeurs autonomes restent sous CUT et aucun routeur opérationnel n’est évalué ici.

Le [protocole](PROTOCOL.md) initial a produit un témoin constant en excluant les réussites des permutations. L’[amendement](AMENDEMENT_AVANT_REJEU.md) corrige le support à partir du consensus **prévu**, puis note les réparations. Le supplément réel de l’aligné est +8,25 points, contre une distribution non constante de témoins [7,49 ; 8,04] à 95 %. [Code](check.py) et [métriques](metrics.json). Rejouer avec le [script amont gelé](../20261215_h1_recurrence_neighbor_decoder/check.py) en argument. Réserve 2022–2026 fermée.
