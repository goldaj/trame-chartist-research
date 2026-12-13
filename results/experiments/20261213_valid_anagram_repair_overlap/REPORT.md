# VALID — 24 entraînements, surtout les mêmes corrections

[Protocole préalable](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [Scores rejoués](../20261213_d1_anagram_block_replay/metrics.json)

Les 24 scores J+1 sont reproduits bit pour bit, avec cible, dates et TWIN identiques (1 826 jours ; TWIN **54,521 %**).

| Famille | Corrections possibles, au moins une version | Vote strict de 7/12 | Corrections / dégradations au vote |
|---|---:|---:|---:|
| Tirages en blocs | 235 | 53,979 % | 160 / 165 |
| Tirages de jours | 253 | 54,004 % | 149 / 155 |

**232 corrections sont communes** aux deux familles (90,63 % des 256 corrections de l'union), et les **157** du TRAIN long figurent toutes dans l'intersection. Le plafond rétrospectif de ce menu atteint **68,361 %**, mais les deux votes réalisables se dégradent. Diversifier les jours d'entraînement change les résultats individuels sans démontrer deux sources indépendantes de correction. Ce diagnostic ne prouve pas qu'un autre sélecteur échouerait ; il montre pourquoi il faut mesurer le recouvrement, pas compter les variantes. Aucun choix de graine ou de quorum après calcul. Précontrôle UTC réussi, réserve fermée. Rejouer depuis le corpus configuré avec `python run.py chemin/vers/metrics-d1.json` (fichier lié ci-dessus).