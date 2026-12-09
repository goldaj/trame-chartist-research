# D1-794 · GAPAGEBALANCE

Le test précédent trouvait des pauses bien plus souvent dans les années anciennes. Ici, on compare les deux périodes avec **exactement autant de clauses de chaque durée et de chaque tranche horaire**. Sept strates sur neuf ont du support dans les deux périodes, donnant **567 clauses par bloc** (sur 633 anciennes et 689 récentes). Le modèle des clauses récentes atteint **54,173 %** et celui des anciennes **53,885 %**. Aucun n’atteint TWIN à **54,521 %**.

| Entraînement à grammaire fixe | Direction équilibrée |
|---|---:|
| 2013–14 apparié | 53,885 % |
| 2015–16 apparié | 54,173 % |
| Moyenne des deux têtes appariées | 53,792 % |
| Réunion appariée (1 134 clauses) | 53,843 % |
| 2015–16 complet | 53,758 % |
| 2013–16 complet | 53,817 % |
| TWIN | 54,521 % |

La réunion appariée n’améliore pas la version couvrant toutes les anciennes années : **+0,026 point** (IC blocs mois [−0,422 ; +0,483]). Sur les 437 clauses d’évaluation, cinq relèvent des deux strates sans support partagé (quatre clauses TRAIN appartenaient à ces strates) ; elles n’ont pas été retirées. Les 567 récentes appariées ne sont pas un nouveau meilleur modèle, et le rapprochement ne garantit pas des marchés identiques au-delà de la durée et de l’heure de reprise. Brier du bras joint 0,247776 contre 0,247736. Les repères répliquent D1-793. Aucune grammaire ajoutée.

[Protocole](PROTOCOL.md) prépublié (`63672466e19c370f47a42084a7a6c587836c23e5`), [code et fixtures](../../../research/token_grammar/gapagebalance_d1_794.py), [agrégats et empreintes d’entrée](metrics.json). Deux répliques identiques des agrégats (`1b99925c2f75adbb440a436679c727113e62cf55cb27dc5776af7b5721b6adc5`) et des sorties privées (`829b21c888e449242474e82824547c7a67f7726472d4cf59591ba936db5bec56`). Commande à partir des entrées épinglées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.gapagebalance_d1_794 SORTIE`. Réserve 2022–26 fermée ; aucun ordre, aucun prix brut ni prédiction individuelle publié.
