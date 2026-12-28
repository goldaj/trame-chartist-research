# Rang d'amplitude conditionnel H+1 : huit enrichissements sans nouvelle direction

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [J+1](../20261228_d1_sign_conditioned_magnitude_rank/REPORT.md)

TRAIN 8 725 heures, 1 429 + 1 429 DEV, paramètres inchangés. SAME diffère d'ALL sur 179/210 origines, ROT-SAME 255/245, ROT-OPP 265/251 et LAG-SAME 908/928. Aucun groupe inconnu sur DEV.

| Bras | Août–sept. BA | Nov.–déc. BA | Borne basse vs LAST août–sept. (pp) | Borne basse nov.–déc. (pp) |
|---|---:|---:|---:|---:|
| LAST | 55,091 | 56,902 | 0,000 | 0,000 |
| ALL | 55,091 | 56,902 | 0,000 | 0,000 |
| SAME | 55,091 | 56,902 | 0,000 | 0,000 |
| OPP | 55,091 | 56,902 | 0,000 | 0,000 |
| JOINT | 55,091 | 56,975 | 0,000 | -0,134 |
| ROT-SAME | 55,091 | 56,902 | 0,000 | 0,000 |
| ROT-OPP | 55,091 | 56,902 | 0,000 | 0,000 |
| LAG-SAME | 55,091 | 56,902 | 0,000 | 0,000 |
| COUNT | 55,091 | 56,902 | 0,000 | 0,000 |
| CONTRAST | 55,091 | 56,902 | 0,000 | 0,000 |

**ALL, SAME, OPP, ROT-SAME, ROT-OPP, LAG-SAME, COUNT et CONTRAST donnent exactement le vecteur LAST sur les deux fenêtres.** JOINT exact LAST en première fenêtre, trois bascules et une bonne réponse nette en seconde (56,975 vs 56,902 %, borne −0,134 pp). Les estimations de probabilité évoluent, par exemple JOINT améliore NLL en première fenêtre de 0,688233 à 0,686724 et OPP en seconde de 0,683669 à 0,681475, sans gain de direction confirmé. Le compte simple J1 ne donne aucune direction nouvelle à H1. Ce résultat porte sur les deux fenêtres, pas tout l'alphabet, ni un refit.

4 096 fixtures (mêmes vérifications que J1), 20 évaluations, deux sorties identiques. Archives natives et empreintes antérieures à 2022 vérifiées, aucune acquisition, prix ou sortie individuelle publiée. Réserve fermée, pas de retuning ni promotion, CUT non apparié.
