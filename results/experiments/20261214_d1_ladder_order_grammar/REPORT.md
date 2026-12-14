# Les marches emboîtées ne dépassent pas TWIN

**51,612 %** sur **1 826 jours** contre **51,543 %** pour les seules statistiques sans ordre, **51,534 %** après permutation des mêmes pas et **54,521 %** pour TWIN. La version ordonnée répare 444 erreurs mais en ajoute 458 ; Brier .24918, moins bon que le témoin frugal .24909. Le résidu d'une paire annulée reste dans la pile et peut participer à une autre annulation ; il ne s'agit pas d'une réécriture du passé. Très faible écart face aux témoins et perte nette face au repère. Pas de promotion.

1 092 jours entraînés avant 2017 ; 1 826 étiquettes recalculées avec accord exact, trois fixtures de clôture UTC passées. [Métriques et empreintes](metrics.json) · [Code](replay.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python replay.py CORPUS_M1 EXPORT_TWIN`; entrées épinglées, aucun résultat par cas ni accès à la réserve.
