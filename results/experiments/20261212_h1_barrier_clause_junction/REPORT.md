# H+1 : la ponctuation entre clauses laisse CUT à égalité

2 856 heures Bitstamp, novembre 2018–21, contextes Binance M1 avec ancre commune, causalité vérifiée. Le premier novembre sert seulement à entraîner. Même marge initiale, même budget sur les bras de segmentation et témoins.

| Variante | BA | Brier | Réparations / nouvelles erreurs vs CUT |
|---|---:|---:|---:|
| CUT | 55,881 % | 0,246214 | — |
| Deux clauses sans interaction | 55,881 % | 0,246407 | 92 / 92 |
| Jonction entre bords adjacents | 55,916 % | 0,246424 | 91 / 90 |
| Interaction entre bords les plus éloignés | 55,741 % | 0,246371 | 94 / 98 |

Une correction nette contre CUT. IC95 par 21 blocs hebdomadaires **[−0,880 ; +0,945] pt** face à CUT ; **[−0,118 ; +0,189] pt** face aux clauses seules et **[−0,249 ; +0,557] pt** face aux bords éloignés. Seules 2018 et 2019 battent la référence, et le Brier du candidat se dégrade contre tous les bras. Les archives et les origines sont les mêmes que le test de resynchronisation : ces résultats ne sont pas indépendants. Hypothèse non retenue, aucun nouveau réglage.

Protocole avant score `a94e535`, code `2084c14` ; garde UTC et mutation du futur passées, deux exécutions identiques. Depuis la racine des caches du test précédent, exécuter `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python /chemin/vers/check.py`. [Programme](check.py) · [Agrégats](metrics.json) · [Protocole](PROTOCOL.md). Réserve fermée.