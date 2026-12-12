# J+1 · La rareté du chemin ne bat pas le résumé du jour

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](METRICS.json). Sur **1 826 jours**, 711 fermetures observées (38,94 %). Les permutations exactes conditionnées aux signes, à la fin et aux séries prévoient une fréquence moyenne de **46,30 %** ; sur **978 jours (53,56 %)**, leur état est déjà déterminé à partir de ces comptes (probabilité 0 ou 1). Ce témoin de permutations n'est pas un modèle du marché.

| Bras apparié | Précision équilibrée |
|---|---:|
| TWIN | 54,521 % |
| Comptes, signe final, nombre de séries | 54,724 % |
| Plus événement observé | 54,571 % |
| Plus probabilité de l’événement sous permutations | 53,690 % |
| Plus résidu événement moins probabilité | 53,605 % |

Le résidu fait **−1,119 point** vs les comptes et séries (IC 95 % par mois **[−1,980 ; −0,262]**). Le résumé simple est légèrement au-dessus de TWIN, mais écart non confirmé **[−0,468 ; +0,887] point**. Pas de promotion. Ici contrôler la rareté n’a pas transformé le découpage en signal. Aucune valeur après la clôture du jour n'entre dans la lettre. Contrôles de préfixe et de minuit UTC réussis ; 1 785 jours d'ajustement, aucune réserve. Rejeu : `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py`.
