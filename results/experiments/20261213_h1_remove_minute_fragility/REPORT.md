# H+1 · La fragilité du signe ne bat pas CUT

[Protocole](PROTOCOL.md) préalable. 25 371 TRAIN, 43 800 origines MONITOR intégralement appariées. Sur 11 402 fenêtres (26,0 %), retirer une minute au moins inverse le sens de la somme. Tests synthétiques de signe, grille et invariance au suffixe réussis.

| Bras | Précision équilibrée | Corrections / nouvelles erreurs vs CUT |
|---|---:|---:|
| CUT | 55,714 % | — |
| Signe simple | 55,647 % | 343 / 374 |
| Signe après retrait de l’amplitude maximale | 55,660 % | 45 / 69 |
| Fragilité signée | 55,702 % | 153 / 159 |

Delta à CUT : −0,013 point, IC mensuel 95 % [−0,094 ; +0,067]. Face au signe naïf : 386 corrections et 361 erreurs ajoutées, même support, IC [−0,058 ; +0,171] point. À J+1, ce même contrôle est un peu meilleur que le signe naïf et son faible avantage sur TWIN n'est pas confirmé. Le transfert H+1 n'apporte pas de réplication convaincante : il est pratiquement à égalité avec le repère et les 312 décisions changées ne corrigent pas davantage d'erreurs. Ne pas retoucher les seuils sur ce lot. Réserve fermée, pas de prix ni décisions individuelles publiés.

Rejeu en copie configurée avec les sources et archives épinglées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python /chemin/vers/run.py`.
