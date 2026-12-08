# H1-704 BODYSTROBE — le corps cadence la lecture des mèches

**Aucun gain de direction.** Choisir d'observer la mèche suivante quand le bilan des corps change de signe ne bat ni la même sélection décalée, ni les marges seules, ni CUT. Le témoin à même nombre de lectures mais concentrées à la fin donne un résultat voisin.

| Variante | Équilibrée | Brier | Corrections / dégradations |
|---|---:|---:|---:|
| CUT | 55,714 % | 0,245642 | 0 / 0 |
| Marges et compte | 55,724 % | 0,245601 | 332 / 330 |
| Masque décalé | 55,721 % | 0,245611 | 396 / 395 |
| Dernières mèches | 55,685 % | 0,245614 | 403 / 418 |
| Lecture déclenchée | 55,700 % | 0,245582 | 504 / 512 |

43 800 origines, 43 056 ajustées ; 25 333 avec lecture, 2 151 déclenchements restent hors fenêtre et sont comptés séparément. Écart vs CUT −0,014 point, IC mensuel 95 % [−0,164 ; +0,134] ; vs décalage −0,021 [−0,163 ; +0,105]. Le score supérieur des marges est nominal, non promu. Le meilleur Brier descriptif appartient à la lecture déclenchée ; il ne valide pas la direction. Les réarrangements sont des témoins sur une fenêtre entièrement close.

[Protocole préalable](PROTOCOL.md) · [métriques](metrics.json) · [code](../../../research/token_grammar/bodystrobe_h1.py). Python 3.12.16 / NumPy 2.3.5. Depuis la racine : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.bodystrobe_h1 sortie`. Vérifié : préfixes immuables, déclenchement reporté, même nombre de lectures entre variantes et mutation future sans effet. Deux replays exacts (3,00 et 2,97 s). Pas de score de prochain symbole, ni réserve 2022–26, ordres ou rentabilité.