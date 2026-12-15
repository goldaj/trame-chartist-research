# H1 : le découpage par mouvement change la plupart des frontières, mais pas le verdict

Sur 17 520 heures BTC, l’horloge par déplacement place la frontière ailleurs qu’à six heures dans 14 547 cas (83,03 %). La durée médiane du dernier morceau est de sept heures (déciles 4 et 10), quasi identique au témoin à mouvement de la veille. Pourtant la direction du modèle ne change que 125 fois par rapport à la coupe fixe.

| Horloge | 2020 | 2021 | Total | Brier |
|---|---:|---:|---:|---:|
| CUT local | 56,830 % | 53,807 % | 55,308 % | 0,246232 |
| Six dernières heures | 56,682 % | 53,325 % | 54,992 % | 0,246321 |
| Mouvement récent | 56,750 % | 53,337 % | 55,032 % | 0,246329 |
| Volume récent | 56,581 % | 53,392 % | 54,974 % | 0,246317 |
| Mouvement de la veille | 56,603 % | 53,336 % | 54,957 % | 0,246327 |

Même taille du token et même modèle pour les quatre horloges. Mouvement récent : +0,041 point vs coupe fixe, IC mensuel apparié [−0,055 ; +0,141]. Contre CUT, 143 corrections et 191 dégradations, IC [−0,480 ; −0,070]. On ne peut pas attribuer aux frontières mobiles une amélioration fiable, et le découpage ne rattrape pas CUT. Référence globale CUT distincte : 55,714 % sur 43 800.

[Protocole](PROTOCOL.md), [code](check.py), [métriques](metrics.json). Contrôle des fenêtres closes strictes et de perturbation de la clôture t−1h, tests de changement d’échelle et trajectoire nulle. Rejouer depuis le même dossier H1 des entrées gelées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python check.py`. Aucune réserve 2022–26 ni publication de sorties individuelles.
