# VALID — À 90 % de spécificité, il faut capter 49 % / 68 % des réparations

[Protocole](PROTOCOL.md) 00fae97. Rejeu avec les modules et empreintes de [l'oracle apparié](../20261212_valid_anchor_pair_oracle/REPORT.md), depuis la racine des archives, `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py` (adapter le chemin du script). Aucun nouveau modèle.

| Part pondérée des décisions dégradables qui sont basculées | Rappel pondéré minimal H+1 | Rappel pondéré minimal J+1 |
|---|---:|---:|
| 0 % | 38,0 % | 54,5 % |
| 5 % | 43,6 % | 61,2 % |
| 10 % | 49,2 % | 67,8 % |
| 25 % | 66,0 % | 87,8 % |
| 50 % | 94,1 % | Impossible (121,2 %) |

Le complet a 55,714 % / 54,521 %, la marge brute des réparations est +11,281 / +10,052 pp, la marge totale des erreurs ajoutables −12,655 / −13,399 pp. Un routage au hasard sur la moitié des désaccords donne en espérance 55,027 % / 52,847 %, donc pire. Même en captant toutes les réparations, ne pas dépasser 55,3 % / 34,1 % des dégradables. Ces contraintes servent à mesurer séparément l'erreur du sélecteur. Elles supposent exactement la cohorte historique et visent le **point 60 %**, pas la borne de confirmation, et ne montrent pas qu'une caractéristique causale peut atteindre ces régimes. Réserve fermée.
