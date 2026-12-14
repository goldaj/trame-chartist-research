# J+1 — remplacer l’échelle par des ratios atténue le désaccord, pas la perte

Même modèle, mêmes 727 origines testées 2020–21. Une journée est représentée par le chemin net divisé par la variation totale et la concentration de cette variation, au lieu de sa taille brute. Les descripteurs de quantité et de syntaxe des nouveaux extrêmes ne changent pas.

| Bras | Brut TRAIN 2016 | Ratios TRAIN 2016 | Brut TRAIN 2013–16 | Ratios TRAIN 2013–16 |
|---|---:|---:|---:|---:|
| Prix | 56,541 % | 55,971 % | 46,346 % | 46,964 % |
| + Quantités | 56,251 % | 54,908 % | 47,986 % | 49,278 % |
| + Syntaxe | 55,371 % | 54,354 % | 48,992 % | 48,396 % |

TWIN sur ce support est à **56,487 %**. Le classement du modèle de syntaxe entraîné long versus court est moins opposé avec les ratios (Spearman **−0,132** contre **−0,271**), mais le score long baisse de 0,596 point (IC95 % par mois **[−2,902 ; +1,838]** points vs syntaxe brute). Même le meilleur point des bras longs relatifs, **49,278 %** avec quantités seules, ne retrouve pas TWIN (IC95 % **[−12,015 ; −2,566]**). Rendre les entrées invariantes au facteur d’échelle n’est donc pas suffisant pour transporter ce modèle entre périodes ; ne pas choisir une normalisation sur ce seul lot.

Les contrôles UTC et la fixture de multiplication positive passent, et la version brute reproduit le test précédent. Entrées M1 et référence TWIN épinglées au [code](records_ratio_geometry.py), aucun label réservé. `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps python records_ratio_geometry.py` reproduit le test dans le checkout de recherche.
