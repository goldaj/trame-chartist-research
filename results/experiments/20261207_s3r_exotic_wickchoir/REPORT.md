# H1-330 WICKCHOIR — mèches et volume à plusieurs échelles

[Protocole](../../../research/s3r_exotic/PROTOCOL_330_WICKCHOIR.md) · [Code](../../../research/token_grammar/wickchoir.py) · [Mesures](metrics.json)

M1/H1/D1 ; retard témoin 24 h. Trois ratios par échelle : dissymétrie des mèches, sa version pondérée par volume, et corps/amplitude pondéré. Fenêtres closes uniquement, mêmes masques. Un témoin modifie la synchronisation des interactions sans retirer les champs propres. Les fixtures séparent deux motifs de clôtures identiques mais de mèches opposées et testent échelle, trous, futur et duplication. Deux exécutions produisent mesures et prédictions locales identiques.

| Bras | Direction équilibrée | Brier | Bascules vs CUT |
|---|---:|---:|---:|
| base | 55,714 % | 0.2456420 | 0 |
| coarse | 55,683 % | 0.2455980 | 523 |
| concat | 55,662 % | 0.2455835 | 684 |
| cross | 55,657 % | 0.2455837 | 686 |
| duplicated | 55,662 % | 0.2455835 | 684 |
| fine | 55,620 % | 0.2456380 | 278 |
| native | 55,706 % | 0.2456301 | 356 |
| shift | 55,664 % | 0.2455834 | 681 |

Sur 43 800 origines (43 056 ajustables), la synchronisation ne bat pas CUT (delta -0,057 point ; IC95 [-0,168 ; 0,053] points) ni le témoin décalé de façon démontrée (delta -0,006 point ; IC95 [-0,035 ; 0,021]). Aucun remplacement de référence ; aucun accès à la réserve. Les autres familles restent actives. Comparaison exploratoire, pas de performance confirmée.

Rejouer en cache : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.wickchoir --out out/h1-330`.
