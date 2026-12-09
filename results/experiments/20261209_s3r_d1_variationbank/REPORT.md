# D1-792 · VARIATIONBANK

L’heure précédente fixe un budget, égal à la somme des carrés de ses rendements. On cherche ensuite deux bougies de même sens franchissant la première moitié en deux étapes, puis deux du sens opposé franchissant la seconde. La règle en M1 ferme **465 jours sur 1 826 (25,5 %)**. Elle change 162 décisions et donne **54,335 % contre 54,521 % pour TWIN** : −0,186 point (IC 95 % par blocs mois [−1,614 ; +1,145]).

| Coupe | Émissions MONITOR | Direction, TRAIN court | Direction, TRAIN long |
|---|---:|---:|---:|
| Renversement, quatre bougies distinctes M1 | 465 | 54,377 % | 54,335 % |
| Renversement, sauts de plusieurs quarts permis | 584 | 54,334 % | 53,775 % |
| Énergie atteinte, sans ordre des signes | 1 823 | 53,156 % | 53,003 % |
| Renversement M5 | 143 | Non ajusté | 54,538 % |
| TWIN | — | 54,521 % | 54,521 % |

Le point M5 ne dépasse TWIN que de +0,017 point nominal, 15 choix changés ; le TRAIN court a 25 clauses, sous le seuil de 40. Le M1 double de 96 à 199 clauses avec 2013–16, mais le gain de direction n’apparaît pas. Brier nominal M1 0,247562 contre 0,247736. La dynamique du budget est causale ; aucun futur total d’énergie de l’heure n’est utilisé pour fixer ses seuils.

[Protocole](PROTOCOL.md) prépublié (`2a053c6337f7118afbd6491b2ce733fcd61f4ff8`), [code et fixtures](../../../research/token_grammar/variationbank_d1_792.py), [agrégats et empreintes d’entrée](metrics.json). Deux répliques identiques des agrégats (`cb06cf7d68b98157daa872255afe47c128d4e361d64e2d58025a2ec3185b3727`) et des sorties privées (`24914fb1c694093a8519ac583794cc308b400e44bdd75e4851f11ee9016eacf6`). Commande à partir des entrées épinglées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.variationbank_d1_792 SORTIE`. Réserve 2022–26 fermée ; aucun ordre, aucun prix brut ni prédiction individuelle publié.
