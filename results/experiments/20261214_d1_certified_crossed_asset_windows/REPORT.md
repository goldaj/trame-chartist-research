# BTC–ETH : l'ordre forcé crée des tokens, sans gain de prévision

**325 origines communes** Binance dans le lot 2021 (pas de juillet), 22 h déjà clôturées avec une marge de 1 h. Pour 304 jours, au moins une des deux orientations a des ordres compatibles donnant à la fois un croisement et une autre classe. Pour **187 jours**, dans au moins un sens, les deux classements uniformes s'accordent sur « croisé » sans que ce soit certifié ; ce compteur n'est pas le nombre de décisions finales modifiées. Trois jours ont les deux sens certifiés et aucun vote.

| Vote avec repli TWIN sur toutes les mêmes origines | Score équilibré | Votes activés |
|---|---:|---:|
| TWIN | 57,231 % | — |
| Croisement certifié | 54,454 % | 46 |
| BTC d'abord dans tous les paquets | 51,992 % | 149 |
| ETH d'abord dans tous les paquets | 51,695 % | 141 |
| Déplacement net BTC sur le même masque certifié | 53,232 % | 46 |

Le vote certifié répare 7 erreurs, en crée 16 ; IC95 % du différentiel [−6,365 ; +0,333] points. Son masque ne couvre que 16 erreurs TWIN. Même avec réparation parfaite et repli, **55,410 %** sur les 1 826 jours de référence. Aucun gain à promouvoir ; la certification reste utile pour éviter de convertir des égalités temporelles en ordre fictif. Précontrôle UTC (3 fixtures), collision de classements, miroir, fenêtres et SHA passés. Pas de fit ou de réserve, ni de prix par cas. Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 60 python d1_certified_crossed_asset_windows.py TWIN.npz ARCHIVES_BTC ARCHIVES_ETH`.
