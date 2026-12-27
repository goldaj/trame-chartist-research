# Transfert horaire de la signature antisymétrique prix-volume

[Protocole](PROTOCOL.md) gelé au commit 0607f5cd512a9dc78f0a179c58d7ed50ecd9f9a7. 8 fits, 16 rejeux, fixtures PASS et 16 hashes. TRAIN 8751. Le premier lancement n'avait pas d'environnement sélectionné (aucune exécution), rattachement cloud puis calcul réussi sans changement. BA en %.

| Fenêtre | N | LAST | BAG | VOL | AREA | JOINT | PERM | PERM-JOINT | ENDPOINT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 1455 | 54.903 | 51.316 | 54.903 | 54.903 | 54.903 | 54.903 | 55.142 | 54.903 |
| 2019NovDec | 1455 | 57.119 | 54.415 | 57.119 | 57.119 | 57.119 | 57.119 | 57.191 | 57.119 |

VOL/AREA/JOINT/PERM/ENDPOINT exactement mêmes décisions que LAST sur 2910 heures. Pourtant 1510/2910 tokens AREA diffèrent de PERM. PERM-JOINT modifie certaines décisions, léger gain nominal (55,142 % vs54,903 et57,191 vs57,119, bornes négatives). Aucune preuve d'un apport du véritable ordre prix-volume. Le caractère géométrique de la représentation et les différences de symboles ne suffisent pas. [Agrégats](metrics.json), [code](run.py), pas CUT apparié, réserve fermée, aucune promotion.
