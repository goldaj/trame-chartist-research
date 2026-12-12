# H1 — Le routeur à l’ancre récente ne change que huit décisions

2017–19, 26 280 heures, 6 590 désaccords admissibles pour Ridge pondéré. MONITOR 2020–21, 17 520 heures (les deux cohortes CUT archivées, pas deux années UTC exhaustives). Les 3 856 désaccords MONITOR ont les données fraîches et retardées. Les décisions du complet et du censuré ne sont pas réestimées.

| Arm | Précision équilibrée | Gain vs CUT, IC 95 % mensuel | Réparées / dégradées |
|---|---:|---:|---:|
| CUT | 55,307951 % | réf. | 0 / 0 |
| Censuré | 53,770956 % | −1,536996 pp [−2,2723 ; −0,7974] | 1 793 / 2 063 |
| Marges seules | 55,307951 % | 0 | 0 / 0 |
| Marges + forme M1 fraîche | **55,331564 %** | **+0,023613 pp** [+0,000256 ; +0,052350] | **6 / 2** |
| Marges + forme retardée 7 j | 55,284338 % | −0,023613 pp [−0,068647 ; +0,016690] | 3 / 7 |

Route fraîche : trois réparations et une dégradation pour chacun des deux millésimes. L’IC séparé par année inclut zéro, et le gain total vient de **huit changements (0,046 % des heures et 0,207 % des désaccords)**. Le pilote franchit de justesse le critère descriptif fixé, mais la borne totale est presque nulle, non corrigée pour la recherche précédente. Ne pas promouvoir, ni régler le seuil sur ces deux années. Prioriser un test qui compare une information distincte (cotations réelles) à cette marge et cette forme gelées ; le routeur n’a capturé qu’une fraction infime de la marge brute de l’oracle. Aucun accès à la réserve ni changement de cible.

Reproduction : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python /chemin/check.py` depuis racine d’archives pré-2022, avec `m1_input.py` issu de [inside-ladder fast clock](../20261212_h1_inside_ladder_fast_clock/check.py) et ses dépendances et [order_helper.py](../20261212_d1_signed_order_inversion/order_helper.py) à côté. Le code contrôle hash, horizon et fenêtres M1. [Protocole](PROTOCOL.md).
