# H1-156 · HULL

**L’enveloppe convexe de la courbe ne bat pas CUT.** Décrire la largeur au cours des 21 clôtures, l’écart au milieu et les cinq dernières positions donne **55,701 % contre 55,714 %** (−0,013 point ; IC apparié mensuel 95 % [−0,069 ; +0,045]). Le modèle change 207 décisions sur 43 800 origines. La géométrie tournée fait presque pareil.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| CUT seul | 55,714 % | 0,245642 |
| CUT + enveloppe convexe de la fenêtre | 55,701 % | 0,245634 |
| CUT + enveloppe convexe du passé réordonné | 55,697 % | 0,245633 |
| CUT + bornes locales glissantes | 55,669 % | 0,245640 |

Le signe d'asymétrie diffère des bornes locales sur **18 938 heures (43,2 %)** à fenêtre entière et **18 813 (43,0 %)** sur la fin. Les trois extensions ont un rang effectif de quatre. Les bords de chaque représentation restent dans le passé ; même si le calcul utilise une fenêtre centrée sur une position intérieure, elle n'inclut aucune donnée après l'origine. Une nouvelle description n'établit pas à elle seule une nouvelle prévision. Rien ne motive une promotion.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_156_HULL.md) · [Code](../../../research/s3r_exotic/hull.py) · [Agrégats](metrics.json). Fixtures triangle, plateau, inversion, échelle et causalité passées, référence CUT et replay bit à bit. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.hull --manifest input-manifest.json --out exotic156`. Réserves intactes.
