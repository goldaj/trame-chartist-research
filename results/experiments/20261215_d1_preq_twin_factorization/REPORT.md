# J+1 : garder la direction TWIN et apprendre l’amplitude du prochain token

[Protocole](PROTOCOL.md) · [rejeu](check.py) · [métriques](metrics.json) · [scripts amont](../20261215_d1_preq_transition_only/REPORT.md). Les distributions d’amplitude selon chaque direction hypothétique sont formées avant la clôture ; aucune direction réelle n’est injectée.

| Cohorte / grammaire | Token exact, amplitude figée | Même direction TWIN, amplitude actualisée | Précision directionnelle inchangée |
|---|---:|---:|---:|
| 2018–19 / Intervalles | 29,32 % | **33,15 %** | 51,32 % |
| 2018–19 / Volume signé | 31,92 % | 32,74 % | 51,32 % |
| 2020–21 / Intervalles | 28,86 % | **31,60 %** | 56,32 % |
| 2020–21 / Volume signé | 30,51 % | 30,51 % | 56,32 % |

Le critère principal, Intervalles 2018–19, gagne **+3,84 points** de top-1 exact, IC apparié par mois **[+0,41 ; +7,36]**, et baisse la log-loss de 1,37671 à 1,35972, entièrement par l’amplitude conditionnelle. En 2020–21 (+2,74 points), l’IC **[−0,68 ; +6,02]** inclut zéro ; la log-loss de 1,38338 ne bat pas le témoin simple TWIN + amplitude TRAIN (1,37844). La variante de probabilité de direction recentrée au seuil natif n’améliore pas régulièrement le top-1. La direction reste exactement celle de TWIN à chaque origine : on ne gagne pas de précision directionnelle. Cette piste offre une manière de viser un meilleur token sans sacrifier la référence de direction ; pas un passage à 60 %. Réserve 2022–2026 fermée.
