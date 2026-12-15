# H+1 — Le découpage par volume déplace les décisions, sans améliorer CUT

| Précision équilibrée | 2018–19 | 2020–21 |
|---|---:|---:|
| CUT | **57,27 %** | **55,31 %** |
| Marge CUT recalibrée | 57,20 % | 55,24 % |
| Découpage adaptatif, horloge seule | 57,05 % | 55,25 % |
| Seuil fixe par jour et contenu | 56,33 % | 55,23 % |
| Seuil réglé à l’ouverture et contenu | 56,80 % | 55,17 % |

Deux fois 17 520 heures sur la même grille, dont 15 814 et 15 735 avec les deux contextes disponibles ; repli identique ailleurs. Le modèle adaptatif complet modifie 2 215 puis 398 décisions. Ses différences face à CUT sont −0,47 et −0,14 point (IC recouvrant zéro). Il ne bat pas non plus son témoin horloge seule sur les valeurs centrales. Pas de motif robuste pour interpréter le contenu des segments sur ces lots. Brier moins bon que CUT.

Le test de suffixe (volumes futurs triplés) ne modifie aucun record antérieur. L'heure de garde et les jours UTC sont conservés ; l'horloge de réception n’est pas testée. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
