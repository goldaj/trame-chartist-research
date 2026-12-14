# H+1 · L’aire rendement-volume ne donne pas de gain à front égal

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json)

| TRAIN | Test | CUT | Aire ordonnée | Covariance instantanée | Volume tourné | Direction nette | Borne basse aire − CUT |
|---|---:|---:|---:|---:|---:|---:|---:|
| long (12301 émissions) | 2020 | 56.819 % | 56.783 % | 56.890 % | 56.806 % | 56.675 % | -0.103 pt |
| long (12301 émissions) | 2021 | 53.813 % | 53.835 % | 53.756 % | 53.848 % | 53.724 % | -0.034 pt |
| near (4069 émissions) | 2021 | 53.813 % | 53.791 % | 53.802 % | 53.505 % | 53.758 % | -0.114 pt |

4 069 et 4 419 tokens, dont 3 975 et 4 327 avant le dernier bloc. À ce même front, l’aire s’oppose 1 444 et 1 686 fois à la covariance sans ordre. Le modèle long ne change pourtant que 29 puis 28 décisions (13 corrections/16 nouvelles erreurs, puis 15/13). Le témoin à volumes tournés fait légèrement mieux que l’aire en 2021 dans le gel long ; leurs bornes sont négatives. La différence de représentation est vérifiée, une valeur prédictive spécifique ne l’est pas.

Le contrôle UTC, l’antisymétrie dans la fixture et les BA de référence passent. L’année 2021 s’arrête à 8 759 origines dans ce regroupement : aucune cible en 2022. Aucun réglage, prix ou décision unitaire à publier, ni ordre ou réserve. Pour reproduire : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py DOSSIER_MINUTES CUT54.npz`.
