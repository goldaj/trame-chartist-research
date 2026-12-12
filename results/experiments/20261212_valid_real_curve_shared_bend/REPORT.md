# VALID — Pivot commun : l'arrondi n'explique pas l'écart de méthode

[Protocole](PROTOCOL.md) gelé avant calcul (aacae68). Rejeu : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py` depuis le répertoire contenant `rate-treasury-pre2022/method.csv`, archive comparative officielle et empreinte décrites dans le [contrôle précédent](../20261212_valid_real_curve_curvature_method/PROTOCOL.md). Les 32 sommets ont confirmé ±1,6 pb, seulement pour le modèle d'arrondi borné ; aucune barre ni prédiction.

| Borne | Signes déterminés HS / MC | Accord | Opposition | Une méthode seule | Aucune |
| --- | ---: | ---: | ---: | ---: | ---: |
| ±2,0 pb | 167 / 128 | 98 | 8 | 83 | 62 |
| ±1,6 pb | 184 / 149 | 110 | 13 | 87 | 41 |
| 0 (descriptif) | 251 / 249 | 184 | 65 | 2 | 0 |

La borne serrée récupère **12 accords** (10 auparavant unilatéraux, 2 indéterminés des deux côtés) mais rend visibles **5 oppositions supplémentaires**. L'écart absolu entre méthodes a une médiane de 2,2 pb, P90 8,2 pb, maximum 15,8 pb. À 1,6 pb, 13/251 éditions (5,18 %) ont deux signes opposés que l'arrondi seul ne peut expliquer suivant l'hypothèse fixée. Pour un alphabet censé être invariant à la méthode, ne pas promouvoir la différence de courbure brute ; si une source ne donne qu'une estimation, l'accord entre méthodes n'y est pas observable. N'évalue ni l'incertitude d'échantillonnage ni la prédiction du BTC. Réserve 2022–26 fermée.
