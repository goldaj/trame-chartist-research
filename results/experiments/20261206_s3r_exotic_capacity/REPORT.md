# H1-101 · CAPACITY : augmenter le calcul ne dépasse pas le décodeur simple de CUT

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/2de9fd8d4ec801c57e62342a00db909286064d99/research/s3r_exotic/PROTOCOL_101_CAPACITY.md), [scores complets](metrics.json), [outil](../../../research/s3r_exotic/capacity.py). 43 800 origines H1 communes 2017–21, vecteur Ridge CUT reproduit exactement. 45 fits / 135 checkpoints CPU, cohorte et entrées CUT fixes.

| Largeur | Paramètres | 16 étapes | 64 étapes | 256 étapes | Temps cumulé* |
|---|---:|---:|---:|---:|---:|
| 8 | 265 | 55.064 % | 55.597 % | 55.531 % | 3.7 s |
| 32 | 1825 | 55.386 % | 55.625 % | 55.511 % | 5.7 s |
| 128 | 19585 | 55.346 % | 55.597 % | 55.470 % | 20.8 s |
| Ridge CUT | — | — | — | 55,714 % (réf.) | — |
| Ridge horaire sans CUT | — | — | — | 55,011 % | — |

\* Temps mur cumulé des quinze fits par largeur (trois graines × cinq plis), premier replay, hors préparation des données. À 64 étapes, le meilleur réseau fait 55,625 %. À largeur 128, augmenter de 16 à 256 étapes donne +0,124 point, mais l'IC apparié mensuel recouvre zéro. À 256 étapes, augmenter de 8 à 128 neurones est à −0,061 point, et le modèle 128×256 est sous Ridge de −0,244 point (IC descriptif −0,465 à −0,011 point). Aucun des trois critères principaux n'est rempli. Le Brier de Ridge CUT (0,245642) reste meilleur que tous les réseaux testés.

La conclusion est bornée à ces architectures et à ces entrées : l'heure fournit plus de cas que D1, mais les MLP testés n'extraient pas plus de signal que Ridge. Une prochaine comparaison ne devrait augmenter la puissance qu'avec un changement justifié de représentation ou d'architecture.

CPU Torch 2.10.0+cpu, NumPy 2.3.5. Graines, empreintes H1/M1 et résultats par pli dans les agrégats. Causalité des entrées CUT, identités des cibles et du seuil, invariance de l'inférence au lot et deux relevés identiques hors chronométrage. Rejouer CUT-54 au préalable avec le manifeste vérifié, puis `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.capacity --manifest input-manifest.json --out exotic101`. Aucune réserve ni valeur par cas publiée.
