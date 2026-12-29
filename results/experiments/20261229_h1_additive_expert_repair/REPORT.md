# Réparation additive des erreurs des experts — H+1

**Résultat négatif.** 30 évaluations (12 témoins plus 3 routeurs × deux fenêtres), deux replays identiques, 16 SHA, 376 contrôles de préfixe, 4 323 origines base TRAIN, 4 416 origines routeur TRAIN, deux fenêtres DEV de 1 443. Pas de réserve 2022–26.

| Bras | Août–septembre 2019 | Novembre–décembre 2019 |
|---|---:|---:|
| LAST | 55.099 % | 56.902 % |
| COUNT8 | 55.381 % | 56.764 % |
| CLOSELOCATION | 55.099 % | 56.902 % |
| GAPBODY | 54.404 % | 56.772 % |
| RANGEVOL | 55.099 % | 56.902 % |
| TREND20 | 55.099 % | 56.902 % |
| VOLUMESHIFT | 55.099 % | 56.902 % |
| WEEKDAY | 50.681 % | 49.510 % |
| VOTE | 55.099 % | 56.902 % |
| MEAN | 55.099 % | 56.902 % |
| VOTE-CAL | 54.707 % | 56.648 % |
| SIGNATURE | 54.775 % | 56.687 % |
| REPAIR-BITS | 55.099 % | 56.902 % |
| REPAIR-GROUP | 55.099 % | 56.902 % |
| REPAIR-PROB | 55.099 % | 56.902 % |

Les groupes de décisions de calibration sont COUNT8 ; CLOSELOCATION/RANGEVOL/TREND20/VOLUMESHIFT ; GAPBODY ; WEEKDAY. Il y a donc bien redondance parmi les experts (4 groupes pour 7 candidats), contrairement au cas J1. Le routeur GROUP écarte trois duplications à l'ajustement, mais ni GROUP, ni BITS, ni PROB ne modifie une seule décision de LAST dans les deux fenêtres (0/2 886 par bras). Le dédoublonnage est conceptuellement pertinent pour éviter une pondération artificielle, mais n'apporte ici aucun signal additionnel. Comparaison contre COUNT8 : −0,283/+0,139 pp, bornes −0,630/−0,071 pp. La diversité des marges ne suffit pas non plus. Le résultat est limité à la famille et au support préenregistrés ; il ne valide pas toute forme de routeur. SHA vérifiées dans le code ; résultats calculés à l'identique deux fois. [Préenregistrement](PREREGISTRATION.md) · [Code](run.py) · [Métriques](metrics.json). Les paires oracle déjà publiées ne sont pas répétées dans les métriques.
