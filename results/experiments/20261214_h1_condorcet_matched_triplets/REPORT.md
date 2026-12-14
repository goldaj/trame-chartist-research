# H+1 · Enjamber un paquet change le front, sans gain stable

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). À chaque clôture de paquet M5, un triplet par bras. Le test contigu est reproduit exactement (garde). Enjambé : 1 052/1 032 émissions ; contigu : 1 047/1 007. Seules 401/390 origines émettent dans les deux bras, dont 217/215 au même front ; 75/88 de ces derniers donnent une orientation opposée. Le découpage change réellement même sans augmenter le nombre d’essais.

| BA sur la grille entière | 2020 (8 760 h) | 2021 (8 759 h) |
|---|---:|---:|
| CUT local | 56,819 % | **53,813 %** |
| Orientation contiguë | 56,854 % | 53,768 % |
| Orientation enjambée | 57,002 % | 53,654 % |
| Net du triplet enjambé | **57,006 %** | 53,757 % |

L’orientation enjambée corrige 38 cas et en abîme 22 en 2020 (borne exploratoire +0,012 point), puis 20/34 en 2021 (borne −0,295). L’amélioration 2020 est au moins aussi grande avec le net sans l’orientation ; elle ne se maintient pas. Pas de promotion ni recherche d’un meilleur saut sur ce même test. Garde UTC et invariance de préfixe réussies. `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_M1 CUT_NPZ`. Aucun prix, cas individuel ni réserve.
