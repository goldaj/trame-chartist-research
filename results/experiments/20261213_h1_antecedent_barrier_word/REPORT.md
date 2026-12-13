# H1 — Mot de franchissement à seuil hérité : aucune amélioration de direction

Le seuil de chaque bloc de dix minutes vient du **bloc terminé précédent**. Inverser les mêmes corps change le mot dans **43 018 / 43 056** fenêtres ajustées (99,91 %). Le nombre de franchissements change aussi, de **168 707** à **168 246** : mêmes corps, seuils et durées de blocs, mais pas même occupation de l’état clos, ce qui limite l’attribution à l’ordre seul.

| Bras (43 800 origines) | Précision équilibrée | Brier | Corrections / dégradations vs CUT |
|---|---:|---:|---:|
| CUT | 55,714 % | 0,24564200 | — |
| Marges seules | 55,714 % | 0,24564205 | 0 / 0 |
| Premiers franchissements réels | 55,635 % | 0,24570888 | 429 / 465 |
| Corps renversés dans chaque bloc | 55,588 % | 0,24569829 | 443 / 499 |

Réel vs CUT : −0,079 point, IC mensuel apparié [−0,221 ; +0,074]. Réel vs renversé : +0,047 point [−0,105 ; +0,200]. Aucun repère amélioré ; les marges dans cette échelle n’ont pas changé de direction. Les trajectoires en sommes de corps ne reconstituent pas les transactions ni les gaps.

[Protocole préalable](PROTOCOL.md) · [Code](run.py). Rejeu cloud depuis la racine du laboratoire, `PYTHONPATH=$PWD:$PWD/deps:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/run.py`. Manifeste M1 SHA-256 `28339cddca031632fb4dad534c0e8e8ea74005b0ac2d76c1432c40872fc2f7ec`. Le premier contrôle a confondu empreinte du contenu et du fichier NPZ et s’est arrêté avant fit ; après correction, deux exécutions identiques. Réserve fermée, rien par origine publié.
