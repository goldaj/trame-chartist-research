# D1-72 · WAVEPACKET

**Dans cette grammaire, ajouter les détails fins dégrade plutôt qu'améliore.** Sur 1 826 jours, passer de 4 à 16 puis 64 champs dyadiques donne **53,74 %, 53,39 %, puis 48,46 %** de précision équilibrée. TWIN seul reste à **54,52 %**. À 64 champs, la baisse est de 6,06 points (IC apparié mensuel 95 % [−8,68 ; −3,41]) et le Brier se dégrade. Le rang de matrice des champs additionnels est exactement 4, 16 et 64 pour candidat et témoins : la version riche n'est pas une duplication.

| Champs ajoutés à TWIN | Normalisation locale | Ordre tourné | Normalisation globale |
|---:|---:|---:|---:|
| 4 | 53,74 % | 54,07 % | 53,82 % |
| 16 | 53,39 % | 53,00 % | 51,74 % |
| 64 | 48,46 % | 49,27 % | 50,06 % |

La fixture sépare une perturbation fine qui ne change aucun des 4 champs grossiers. L'effet observé est pourtant compatible avec un surajustement ou du bruit à cette granularité, pas une preuve que les tokens riches soient toujours moins bons. La normalisation locale à 16 champs dépasse le témoin global dans les cinq années de ce lot, mais le contraste ne passe pas la borne corrigée sur neuf comparaisons et reste sous TWIN. Aucun candidat promu, aucun lot indépendant consulté.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_72_WAVEPACKET.md) · [Code](../../../research/s3r_d1/wavepacket.py) · [Résultats et rangs](metrics.json). Fixtures plat, information fine, échelle et causalité passées ; référence TWIN reproduite au bit près et replay exact. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.wavepacket --out daily72`. Réserves intactes.
