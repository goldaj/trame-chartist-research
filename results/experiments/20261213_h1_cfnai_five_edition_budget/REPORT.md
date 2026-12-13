# H1 · Cinq éditions d’activité CFNAI : plafond de 59,02 % même à 30 jours

Les [cinq publications attestées](../20261213_world_cfnai_live_vintage_chain/REPORT.md) sont projetées à partir de minuit UTC le lendemain de chaque publication. Ce contrôle ne lit **aucune valeur de l’indice** ; il mesure combien d’erreurs CUT sont exposées par une règle qui ne pourrait agir qu’après ces dates.

| Durée du masque | Heures uniques | Erreurs CUT accessibles | Plafond rétrospectif |
|---|---:|---:|---:|
| 6 h | 30 | 17 | 55,754 % |
| 24 h | 120 | 62 | 55,856 % |
| 7 j | 816 | 359 | 56,532 % |
| 30 j | 3 432 | 1 448 | **59,015 %** |

Repère **55,714 % CUT** sur 43 800 origines. La fenêtre 30 j fusionne 144 heures de recouvrement plutôt que de compter deux fois une même erreur ; un trou historique commun de 24 h n’est pas complété. Avec les quatre éditions pour lesquelles une révision est chiffrée, même à 30 j le plafond tombe à **58,341 %**. Aucune hypothèse autonome capable d’atteindre 60 % avec seulement ces éditions et cette définition de perturbation. Cela ne borne pas la série complète 2017–21 ni son usage comme contexte conditionnel.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). `OPENBLAS_NUM_THREADS=1 python run.py <archive CUT>`. Aucun ajustement, signal, score nouveau, transaction ou accès à la réserve.
