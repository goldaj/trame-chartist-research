# Prior légal auto-bord H+1 : aucune nouvelle direction

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [J+1](../20261228_d1_self_border_legal_prior/REPORT.md)

14/14 BA nominales du lot H1 d'origine reproduites. Les enveloppes 36,72,64,12,78,36 sur 90 sont identiques à J1 ; toutes les entrées sont comprises. 8 740 heures TRAIN, 1 444+1 444 DEV. Masse 4 inchangée, pas de nouveau choix de paramètres.

| Bras | Août–sept. BA nominale et légale | Nov.–déc. BA nominale et légale | Déplacement maximal de probabilité (pp) |
|---|---:|---:|---:|
| BORDER | 54,807 | 56,707 | 0,024 |
| MIRROR | 54,627 | 56,433 | 0,043 |
| ANTI | 54,706 | 56,054 | 0,022 |
| FIX4 | 55,058 | 56,932 | 0,049 |
| CLOCK-LAG | 54,970 | 56,139 | 0,014 |
| TOKEN-LAG | 54,663 | 56,635 | 0,025 |

**0 changement de décision dans les 12 comparaisons**, soit 17 328 comparaisons par origine et bras (pas des marchés indépendants). NLL marginalement améliorée dans les 12 cas, max déplacement 0,048915 pp, bien inférieur aux 4,498 pp observés à J1. Le FIX4 2018 quotidien était l'exception de bascules ; aucune ici. LAST 55,058/56,932 %, FIX4 lui est identique. Ce résultat porte uniquement sur les deux fenêtres observées ; pas une preuve d'identité sur tout l'alphabet. Pas de progrès prévisionnel.

26 évaluations dont 14 replays, 6 561 mots synthétiques, 32 805 exécutions, 262 440 contrôles de préfixe et 1 970 durées exactes. Deux sorties identiques, SHA16 contrôlés, aucune nouvelle acquisition, prix ou sortie individuelle publiée. Réserve fermée ; pas de retuning ni promotion, CUT non apparié.
