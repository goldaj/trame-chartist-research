# VALID · Les seuils éloignés expliquent où le partage ordinal perd le plus

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). Rejeu des quatre bras originaux à précision publiée identique ; contrôle UTC et résidu du gradient central vérifiés. Même cohorte de 1 826 jours, mêmes 14 champs et même prévalence TRAIN pour décider le sens.

| Partage de pente | Précision équilibrée | Brier | Réparées / ajoutées vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Signe logistique seul | 54,707 % | 0,247484 | 62 / 56 |
| Signe et seuils proches ±1 % | 53,631 % | 0,247959 | 97 / 111 |
| Signe et seuils éloignés ±3 % | 51,504 % | 0,248805 | 162 / 212 |
| Tous les seuils | 51,267 % | 0,248565 | 140 / 195 |

IC du proche contre TWIN **[−2,46 ; +0,51]** points ; celui de l'éloigné **[−4,89 ; −1,31]**. Au point optimal du signe sur TRAIN, les gradients des seuils −3/−1/+1/+3 % ont des cosinus moyens de **0,143 / 0,215 / 0,444 / 0,036** avec celui du signe, avec respectivement **1 / 0 / 0 / 1** valeurs négatives sur cinq plis. Les gradients lointains sont peu alignés en moyenne, pas systématiquement opposés. Deux niveaux préspécifiés renseignent ce mécanisme sans justifier un dosage optimisé sur la même période. Réserve fermée ; aucun cas ou prix publié.
