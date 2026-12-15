# J+1 : réapprendre les transitions seules ne suffit pas

[Protocole](PROTOCOL.md) · [rejeu](check.py) · [métriques](metrics.json) · [scripts amont et entrées](../20261215_h1_preq_exact_earlier_replication/REPORT.md). Deux cohortes : 730 jours en 2018–19 (344 jours d’initialisation) et 731 jours en 2020–21 (1 074 jours d’initialisation), sur support commun de tous les modes à chaque cohorte.

| Grammaire / cohorte | Figé | Biais seul | Biais + transitions | Biais + quatre traits de forme | Complet |
|---|---:|---:|---:|---:|---:|
| Intervalles 2018–19 | 26,58 % | 30,00 % | 30,00 % | 31,51 % | **33,15 %** |
| Intervalles 2020–21 | 29,82 % | 29,55 % | 29,14 % | 31,05 % | **32,56 %** |
| Volume signé 2018–19 | 30,14 % | 29,73 % | 31,23 % | **32,88 %** | 32,33 % |
| Volume signé 2020–21 | 29,55 % | **30,37 %** | 30,10 % | 28,04 % | 29,82 % |

Critère principal Intervalles 2018–19 : réapprendre les transitions plutôt que quatre traits perd **1,51 point** de top-1, IC apparié par mois **[−3,54 ; +0,82]** ; écart non tranché. En revanche, la version complète gagne **6,58 points** sur le figé [2,77 ; 10,56] sur cette cohorte, mais le gain récent de +2,74 points reste incertain [−0,98 ; +6,82]. Le témoin de forme n’actualise que les quatre premiers traits ; il ne teste pas toutes les sous-familles chartistes.

La direction ne suit pas : pour Intervalles complet **48,38 % contre TWIN 51,32 %** en 2018–19 et **53,26 % contre 56,32 %** en 2020–21. Figer les autres poids conserve l’initialisation à l’identique, et aucun label n’est consommé avant sa clôture nominale. Pas de preuve d’un avantage directionnel, pas de test de délai de réception ici. Réserve 2022–2026 fermée.
