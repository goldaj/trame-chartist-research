# VALID · Le léger écart d’AFFINEBREAKH ne résiste pas aux vérifications
Sur les 43 800 origines historiques de [H1-938](../20261210_s3r_exotic_affinebreak/REPORT.md), sans nouvel ajustement : 55,726 % contre 55,714 % CUT. Le **+0,012 point** est compatible avec zéro pour chaque durée préspécifiée.

| Blocs de mois contigus | IC 95 % apparié, points | Borne unilatérale 95 %, points |
|---:|---:|---:|
| 1 | [−0,034 ; +0,056] | −0,027 |
| 3 | [−0,041 ; +0,064] | −0,032 |
| 6 | [−0,039 ; +0,068] | −0,032 |
| 12 | [−0,039 ; +0,069] | −0,032 |

Deux années sur cinq donnent un écart positif ; sans 2017, l’écart agrégé devient **−0,014 point**. Ce sont des vérifications sur le même lot exploratoire, pas cinq validations indépendantes. Les résultats confortent la décision de ne pas promouvoir le candidat ; les blocs circulaires simulent la dépendance temporelle, mais ne modélisent pas tous les changements de régime. Pas de nouvel essai de grammaire, pas de réserve lue, pas de gain confirmé.

[Protocole](PROTOCOL.md) · [Agrégats](metrics.json) · [Code](../../../research/trame_parallel/valid_affine_blocks.py). Pour reproduire, générer d’abord l’archive privée avec H1-938 puis passer son chemin en argument au script VALID (un fil CPU, aucune donnée de marché lue par l’audit). Deux exécutions identiques octet pour octet ; aucun fichier de prévisions publié.
