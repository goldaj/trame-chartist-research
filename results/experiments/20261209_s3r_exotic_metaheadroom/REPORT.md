# H1-740 · METAHEADROOM — ce qu'un sélecteur entre cinq familles pourrait, au mieux, récupérer

| Lecture | Toutes les 43 800 origines | 36 639 origines communes |
|---|---:|---:|
| CUT | 55,714 % | 56,154 % |
| Vote majoritaire de cinq pilotes | 55,669 % | 56,079 % |
| Ne basculer que si les cinq sont unanimes | 55,731 % | 56,173 % |
| **Oracle qui connaît la vraie direction** | **63,069 %** | **63,607 %** |

Le portefeuille contient six suites de décisions distinctes avec CUT. Sur 19 396 erreurs de CUT, au moins une alternative corrige 3 220 cas (16,60 %) ; dans 2 070 cas, une seule alternative corrige. Ces cas uniques ne sont pas répartis uniformément : 991 rareté conjointe, 768 miroir, 174 transfert d'échelle, 98 suppression et 39 comparaison de places. Cela montre une diversité d'erreurs, pas une possibilité de les reconnaître en temps réel.

Pour atteindre 60 % sur le lot complet avec ces décisions, le sélecteur devrait récolter **58,27 % du gain équilibré théorique** sans introduire d'autre erreur. Si le sélecteur occasionne de nouvelles erreurs, il lui faut davantage. Sur le sous-ensemble commun et plus favorable à CUT, cette fraction est 51,60 %, sans remplacer le résultat complet. Le vote réellement exécutable reste près de 55,7 %. Le +0,016 point nominal du vote unanime n'est pas une amélioration établie.

[Protocole](PROTOCOL.md), [agrégats et empreintes d'archives](metrics.json), [outil](../../../research/token_grammar/metaheadroom_h1_740.py). Seuil, dates, classes, prévalences et CUT comparés exactement ; fixture à classes déséquilibrées, deux replays identiques. Aucun entraînement ni choix sur ces résultats. L'oracle est un plafond pour cet ensemble seulement et ne peut pas prévoir sans la réponse ; aucune réserve ouverte. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/metaheadroom_h1_740.py exotic740/metrics.json`.
