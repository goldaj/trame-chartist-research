# H1 — Des seuils de volume connus dès la fermeture de chaque heure

| Bras | 2020 direction | 2021 direction | 2020 Brier ↓ | 2021 Brier ↓ |
|---|---:|---:|---:|---:|
| CUT local | **56,830 %** | 53,807 % | **0,244244** | **0,248220** |
| Coïncidence sans ordre | 56,167 % | 53,511 % | 0,244668 | 0,248250 |
| Précédence causale | 55,997 % | **53,891 %** | 0,245223 | 0,248566 |
| Témoin rotation | 56,197 % | 52,905 % | 0,244720 | 0,248991 |

La précédence sur valeurs classées au fil des clôtures change le token 4 343/4 469 fois face à la rotation (24 symboles constatés, contre 8 sans ordre). Le vrai ordre est sous les deux témoins en 2020 ; en 2021 il fait mieux, mais l’écart de +0,084 point contre CUT est compatible avec zéro (intervalle par mois [−0,493 ; +0,633]) et le Brier est moins bon. **406 réparations/477 dégradations**, puis **777/770**. Pas de progrès répété.

L’horloge ne produit ni rang rétrospectif ni indisponibilité masquée : 36 clôtures exactes, 12 marques issues de leurs 24 prédécesseurs, fixture de non-réécriture et d’invariance positive passée. 26 279 origines initiales, mêmes 8 760 origines annuelles, retour de vérité après chaque clôture. Aucune réserve inspectée. Rejouer à partir des entrées épinglées du [test horaire précédent](../20261216_h1_append_only_innovation_arcs/REPORT.md). [Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json).
