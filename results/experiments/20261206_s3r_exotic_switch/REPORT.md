# Cycle 21 · SWITCH : prototypes supervisés sans recouvrement avec le décodeur

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/d33ce8cfbbb2d0323730467ad5771868b8d5fdfb/research/s3r_exotic/PROTOCOL_21_SWITCH.md). BTC/USD Bitstamp H1. 43 239 origines pour les dictionnaires avant 2018, 17 520 en 2018–19 pour tous les décodeurs, 20 écartées à la frontière. Les 17 520 cas MONITOR ne changent pas. Les étiquettes ne servent à répartir les exemples que dans le premier bloc.

| Bras | Direction équilibrée | Brier |
|---|---:|---:|
| Fréquence TRAIN décodeur | 50,00 % | 0,249924 |
| Ridge20 | 53,07 % | 0,249330 |
| Ancre ORBIT + heure UTC | 54,67 % | 0,247642 |
| Ancre + 12 descripteurs continus | 54,12 % | 0,248390 |
| 2 prototypes supervisés | 54,67 % | 0,247642 |
| 16 prototypes supervisés (primaire) | 54,67 % | 0,247645 |
| 64 prototypes supervisés | 54,67 % | 0,247643 |
| 16 prototypes non supervisés | 54,68 % | 0,247645 |
| 16 prototypes supervisés sur labels déphasés en TRAIN | 54,67 % | 0,247645 |

Primaire : −0,009 pp vs ancre (IC apparié mensuel [−0,054 ; +0,036]), −0,012 pp contre ATLAS apparié (IC [−0,029 ; 0]). Les centres par classe n'ajoutent pas de direction au décodeur. Aucune promotion et aucun changement de population pour l'évaluation.

Vérifications : séparation et embargo, affectation sur fixture et somme des poids. Deux exécutions identiques octet pour octet pour métriques, cas bruts et dictionnaires. `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.switch --out exotic21` sous Python 3.12.16 / NumPy 2.3.5. [Métriques et empreintes](metrics.json), données par cas et centres appris hors Git, aucun jeu réservé ouvert.

**Suite** : tester une grammaire des retournements cumulatifs (changements de phase confirmés à la clôture, différences de somme et de durée sur fenêtres longues). Éviter d'augmenter seulement le nombre de prototypes.
