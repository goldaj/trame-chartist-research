# D1-81 · WEEKTURN

**Adapter la lecture au week-end ou à son basculement dégrade le résultat global.** Le modèle donne **52,50 % contre 54,52 %** pour TWIN (−2,02 points ; IC mensuel apparié 95 % [−3,78 ; −0,22]), aucun pli annuel gagnant face à TWIN. La différence dépend du jour, mais les sous-groupes sont descriptifs.

| Variante | Sur les 1 826 origines | Week-end, 522 jours | Autres, 1 304 jours |
|---|---:|---:|---:|
| TWIN seul | 54,52 % | 54,69 % | 55,13 % |
| Interactions week-end / basculement | 52,50 % | 55,19 % | 52,43 % |
| Même calendrier décalé de 2 jours | 53,28 % | 54,05 % | 53,88 % |
| Même calendrier décalé de 4 jours | 52,50 % | 54,04 % | 52,76 % |

Le Brier global passe de 0,247736 à 0,248680. Les 28 colonnes additionnelles ont un rang effectif de 27 dans le premier TRAIN, comme les témoins. Le calcul du groupe est déterministe et connu à l'origine : le modèle ne lit aucun rendement de la journée prédite. Un résultat légèrement supérieur le week-end ne justifie ni de supprimer les autres jours ni de sélectionner ce candidat ; la précision équilibrée totale n'est pas la moyenne arithmétique des précisions de sous-groupes.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_81_WEEKTURN.md) · [Code](../../../research/s3r_d1/weekturn.py) · [Agrégats](metrics.json). Fixtures dates UTC, phase, échelle et futur passées, TWIN et replay bit à bit. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.weekturn --out daily81`. Réserves intactes et pas de nouveau corpus.
