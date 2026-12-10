# H1-948 · PERSPECTRUM-GUARD : la fragilité est mesurable sans fermer le mot

On mesure le nombre de lectures perdues si l’une des dix bougies passées est masquée, plutôt que d’attendre la robustesse totale. Seuls **44 préfixes sur 43 800** seraient robustes à tous les masquages (0,10 %). La version graduée traite toute la cohorte.

| Variante | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| Pertes après masquage, TRAIN long | 55,723 % |
| Pertes après masquage, TRAIN court | 55,590 % |
| Nombre d’ordres lisibles sans masquage, TRAIN long | 55,689 % |
| Contenu sans ordre, TRAIN long | 55,657 % |
| Intérieur permuté, TRAIN long | 55,692 % |

Le long corrige 325 directions et en dégrade 319. Δ +0,009 point contre CUT, IC [−0,086 ; +0,109], Brier 0,245637 contre 0,245642. Les champs gradués changent bien la sortie, mais aucun gain établi et aucune sélection à partir de MONITOR. Aucune nouvelle frontière canonique.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/perguard_h1_948.py) · [Agrégats](metrics.json). Deux sorties identiques, réserve fermée. Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/perguard_h1_948.py out/perguard`.
