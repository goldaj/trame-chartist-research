# H1-271 — LATCH : conserver un avis fort n'améliore pas la direction

LATCH conserve pendant huit origines contiguës, origine présente comprise, le signe du dernier écart de CUT à son seuil supérieur à deux points, même lorsqu'il retourne en zone neutre. Le token contient cet état, son âge signé et ses interactions avec WHOLE/HOUR.

| Variante | Exactitude équilibrée | Brier | Changements vs CUT |
|---|---:|---:|---:|
| CUT gelé | 55,7143 % | 0,245642 | 0 |
| LATCH | 55,6859 % | 0,245633 | 888 |
| État instantané | 55,7272 % | 0,245632 | 280 |
| LATCH décalé de quatre heures | 55,6992 % | 0,245646 | 261 |

43 800 origines 2017–21 ; 42 373 ajustées, 58 mois utilisables. Écart LATCH−CUT −0,0284 point, IC95 % apparié [−0,154 ; +0,095] point. LATCH devant CUT dans 25/58 mois ; 24/58 devant le témoin instantané, 28/58 devant le décalé. L'amélioration du Brier est plus faible que celle du témoin instantané. Le poids équilibré de l'ensemble des décisions modifiées est 2,029 %, inférieur à l'écart de CUT à la cible 60 %. Aucun nouveau modèle de référence.

Fixtures : mêmes clôtures neutres, états mémorisés opposés ; seuil exact, trou, changement futur et remplacement des labels d'évaluation. Replay identique des métriques et prédictions privées. Aucun téléchargement, accès aux réserves ou ordre. Protocole `a2840466ea5c178233a1c8355d834dfb6137f831`. Code `research/s3r_exotic/latch_h1_271.py`, commande `python -m research.s3r_exotic.latch_h1_271 --out exotic271`. [Métriques](metrics.json).
