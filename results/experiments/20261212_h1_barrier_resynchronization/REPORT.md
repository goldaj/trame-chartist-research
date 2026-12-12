# H+1 — Le parseur de barrières bat ses témoins simples, pas CUT de façon robuste

[Protocole](PROTOCOL.md) 5df9e4d. Quatre novembres 2018–21 : **2 856 heures exactement communes** au [pilote précédent](../20261212_h1_ohlc_return_to_edge/REPORT.md), 21 blocs hebdomadaires. États causaux, préfixe et fixtures vérifiés. Sur des fenêtres de 5/20 min, **261/622** origines aboutissent à un dernier côté certain après avoir eu un dernier côté inconnu.

| Bras | BA | Brier |
|---|---:|---:|
| CUT | 55,881 % | 0,246214 |
| Comptage/âge des touches | 55,286 % | 0,246288 |
| Parseur certain | 56,161 % | 0,246350 |
| Inconnu conservé après ambiguïté | 55,916 % | 0,246688 |
| Ordre imputé par le corps | 55,706 % | 0,246323 |

Parseur − CUT **+0,281 point** [−0,773 ; +1,228], 92 corrections / 84 nouvelles erreurs. Différences hebdomadaires descriptives face aux touches seules **+0,875 pt [0,333 ; 1,364]**, au corps **+0,455 pt [0,103 ; 0,814]**, à l'ambiguïté conservée **+0,246 pt [−0,413 ; +0,998]** ; pas de correction de multiplicité ni preuve que la resynchronisation apporte ce gain. Le Brier se dégrade par rapport à CUT. Le contraste à CUT est positif en 2018 et 2019, négatif en 2020/2021. Garder comme piste de représentation, pas comme candidat validé. Commande `PYTHONPATH=. python /chemin/check.py` depuis racine des archives, mono-CPU. Aucune réserve ni cas individuel publié.
