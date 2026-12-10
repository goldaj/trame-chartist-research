# WORLD — la cotation change-t-elle les retours centrés ?

Sur 5 770 origines synchronisées, comparaison entre ETH/BTC direct et ETH/BTC reconstitué par les deux jambes USDT de la même place. Le retour centré ferme sur 648 fenêtres pour ETH/BTC direct (11,23 %), contre 3 373 (58,46 %) pour le retour ordinaire.

| Cotation de remplacement | Règle | Clôtures identiques | Durée changée | Perdues | Ajoutées |
|---|---|---:|---:|---:|---:|
| ETH/BTC reconstitué | Centrée | 597 | 4 | 47 | 52 |
| ETH/BTC reconstitué | Ordinaire | 2 937 | 313 | 123 | 106 |
| ETH/USDT direct | Centrée | 110 | 53 | 485 | 708 |
| ETH/USDT direct | Ordinaire | 634 | 1 764 | 975 | 1 420 |

La règle centrée a l'air bien plus stable sur toutes les heures (1,79 % d'écarts contre 9,39 %), surtout parce qu'elle ferme moins. Parmi les fenêtres avec clôture dans au moins une des deux cotations en BTC, l'écart est **14,71 % contre 15,58 %**. Si les deux ferment, elle conserve mieux l'instant (4 durées différentes sur 601 contre 313 sur 3 250). Changer réellement le numéraire en USDT ne conserve pas les mêmes fenêtres. Ni cette stabilité ni le comptage des heures chevauchantes ne constitue une preuve directionnelle.

Archives et checksums épinglés dans les métriques, à t−3 h ; deux exécutions identiques, aucun ajustement, cible ou accès à la réserve. Reproduction : `PYTHONPATH=. python research/trame_parallel/world_centered_quote.py`.
