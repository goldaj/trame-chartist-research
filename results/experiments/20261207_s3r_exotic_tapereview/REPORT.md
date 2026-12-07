# H1-329 TAPEREVIEW — audit avant le lot suivant

[Protocole](../../../research/s3r_exotic/PROTOCOL_329_TAPEREVIEW.md) · [Code](../../../research/s3r_exotic/tapereview_h1_329.py) · [Mesures](metrics.json)

22 dates du calendrier vérifiées : **16 TRAIN et 6 MONITOR** (sur trois mois), avec 368 et 138 origines maximales. La partition est au 1er octobre 2019 ; le rapport H1-328 avait attribué par erreur ses deux dates à TRAIN. Le protocole est conservé tel que figé et l’erratum est reporté dans les résultats. Aucun modèle n’avait utilisé cette attribution. Les 4 et 11 juillet restent exclus au plafond.

85,22 MiB chargés, 106,78 restants sur 192. Il faut encore au minimum 16 jours TRAIN et 4 MONITOR. Les 20 jours restants entreraient au coût moyen observé (85,22 MiB) ou médian (90,30), mais pas au p90 (118,50). Le coût moyen maximal est 5,34 MiB/jour qualifié. Ce n’est pas une garantie : refus et calendrier inchangé peuvent restreindre le corpus. Conserver 8 MiB par date et revue à 96 MiB. À ce point, une seule nouvelle date reste possible sans que sa borne franchisse la revue ; ne pas relancer une date refusée. Deux lectures identiques ; aucun réseau, aucune cible ou réserve.
