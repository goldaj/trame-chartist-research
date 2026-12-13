# J+1 · Un or plus ancien ne suffit pas si les séances ne coïncident pas

[Protocole](PROTOCOL.md) gelé avant exécution. Neuf mois de bid XAU/USD épinglés dans [XAUSEPARATE](../20261209_s3r_d1_xauseparate/REPORT.md), indépendants de PAXG, **4 457** heures passent la garde de fraîcheur du bid. BTC/USD Bitstamp, même fenêtre UTC ; précontrôle minuit réussi et deux exécutions concordantes. Les données n'offrent **aucun jour complet** pour la fenêtre de 21 h sur ce lot, avec le témoin or retardé de 24 h. Cela ne signifie ni absence de cotation dans tout l'historique, ni taux nul.

| Fenêtre de 7 h avant clôture 17 UTC | Jours complets | Au moins une coupe : USD / ratio / ratio or retardé | Intersection | Coupe présente et déplacée |
|---|---:|---:|---:|---:|
| TRAIN | 83 | 8 / 12 / 7 | 0 | 1 |
| MONITOR | 66 | 12 / 8 / 9 | 2 | 0 |

La fenêtre plus courte restaure 149 journées de cotation admissibles, mais pas les 40 jours TRAIN coupés dans les trois bras ni les 100 jours MONITOR complets exigés. Aucun ajustement. Une source plus longue de même type ne doit pas être collée à PAXG ; avant de chercher un accès, mieux vaut tester si un token de séances distinctes (avec âge et marché fermé) a un support suffisant, sans prétendre former un ratio intrabarre hors recouvrement. Le mouvement dans les cinq dernières minutes est un proxy, pas une horloge de réception. Aucun prix ni décision publiée, réserve fermée.

Rejouer depuis une copie configurée avec les sources et archives épinglées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python /chemin/vers/run.py`.
