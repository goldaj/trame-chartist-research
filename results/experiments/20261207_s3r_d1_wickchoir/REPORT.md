# D1-253 WICKCHOIR — mèches et volume à plusieurs échelles

[Protocole](../../../research/s3r_d1/PROTOCOL_253_WICKCHOIR.md) · [Code](../../../research/token_grammar/wickchoir_d1.py) · [Mesures](metrics.json)

H1/D1/W1 ; retard témoin 7 jours. Trois ratios par échelle : dissymétrie des mèches, sa version pondérée par volume, et corps/amplitude pondéré. Fenêtres closes uniquement, mêmes masques. Un témoin modifie la synchronisation des interactions sans retirer les champs propres. Les fixtures séparent deux motifs de clôtures identiques mais de mèches opposées et testent échelle, trous, futur et duplication. Deux exécutions produisent mesures et prédictions locales identiques.

| Bras | Direction équilibrée | Brier | Bascules vs TWIN |
|---|---:|---:|---:|
| base | 54,521 % | 0.2477358 | 0 |
| coarse | 53,927 % | 0.2475855 | 128 |
| concat | 53,969 % | 0.2476164 | 123 |
| cross | 54,080 % | 0.2476101 | 125 |
| duplicated | 53,969 % | 0.2476164 | 123 |
| fine | 54,165 % | 0.2477096 | 45 |
| native | 53,809 % | 0.2477998 | 49 |
| shift | 53,986 % | 0.2476056 | 125 |

Sur 1 826 origines (1 706 ajustables), la synchronisation ne bat pas TWIN (delta -0,441 point ; IC95 [-1,889 ; 1,082] points) ni le témoin décalé de façon démontrée (delta 0,093 point ; IC95 [-0,343 ; 0,502]). Aucun remplacement de référence ; aucun accès à la réserve. Les autres familles restent actives. Comparaison exploratoire, pas de performance confirmée.

Rejouer en cache : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.wickchoir_d1 --out out/d1-253`.
