# VALID · Le vrai ordre du financement a des effets opposés selon l’horizon

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Mesures](metrics.json)

| Comparaison, 2021 | Δ BA H+1 (8 760 h) | Δ BA J+1 (365 j) |
|---|---:|---:|
| Profil seul → tête réajustée, contraste neutralisé | −0,023 pt | −0,267 pt |
| Contraste neutralisé → vrai ordre, à tête fixe | **−0,181 pt** | **+1,377 pt** |
| Profil seul → vrai ordre | −0,204 pt | +1,110 pt |
| Valeur permutée → vrai ordre, à tête réellement identique | **−0,137 pt** | **+1,110 pt** |

Le vrai contraste à tête fixe répare **61** heures et en dégrade **77**, alors qu’il répare **19** jours et en dégrade **14**. La baisse de BA horaire est due pour **88,8 %** au contraste d’inférence et non au simple réajustement des autres coefficients. Brier se dégrade à H+1 (+0,0000964 contre le contraste neutralisé) et s’améliore à J+1 (−0,0004273). Le remplacement par la valeur permutée garde les poids identiques : la divergence des résultats n’est donc pas uniquement un effet de l’entraînement de deux têtes différentes.

Ce résultat décompose les pilotes ; il ne valide pas une règle d’achat ni un gain BTC confirmé. Les deux horizons partagent les mêmes règlements sous-jacents ; le modèle à l’heure, contrairement au quotidien, reçoit aussi l’âge. L’ordre réel reste sous CUT/TWIN dans les deux rapports originaux, et l’IC du gain descriptif J+1 contre le profil seul traverse zéro. Pas de nouveau seuil, pas de test indépendant ni de réserve. Agrégats des trois bras reproduits à 1e-8 près, deux relectures concordantes. Rejouer : `python run.py H1 ARCHIVE_CUT ZIPS_BTC ZIPS_ETH` ou `D1 ARCHIVE_TWIN` avec les mêmes ZIP.
