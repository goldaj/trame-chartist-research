# Stabilité à la suppression d'un épisode H+1

**Verdict : stabilité d'ajustement partiellement restaurée, aucun signal promu.** Protocole et code gelés avant calcul : [PROTOCOL](PROTOCOL.md), commit `0269389c2ef10a33cd6a31ddf752c96c9ee284f6`. 16/16 SHA exacts, 4191 contrôles synthétiques/comptage, 364 préfixes inchangés. 4215 origines TRAIN, 2380 épisodes, 1107 répétés (maximum 8). Deux exécutions identiques octet pour octet (3,71 et 3,35 s) ; SHA-256 agrégat `092f411cd4dafbcf3e486e0c36d4945a4ac8908323881a8df1ae6dba0fdd20c3`. 34 scores dont 10 reprises et 24 nouveaux. Aucun prix ni prévision unitaire publié.

| Famille | Cellules observées TRAIN | Stables chaque origine | Stables chaque épisode | Intersection |
|---|---:|---:|---:|---:|
| COUNT | 15 | 13 | 13 | 13 |
| FULL | 59 | 52 | 47 | 46 |
| LEN-BAG | 24 | 23 | 23 | 23 |
| ROT | 60 | 55 | 50 | 50 |

### Résultats

2019AugSep (1335 heures)

| Bras | BAcc % | Réparations | Dégradations | Borne inf. vs LAST (pp) | vs RAW (pp) | vs ROT (pp) |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 54,954 | 0 | 0 | 0,000 | 0,000 | 0,000 |
| COUNT-RAW | 55,268 | 4 | 0 | 0,078 | 0,000 | -0,158 |
| COUNT-SINGLE | 55,268 | 4 | 0 | 0,078 | 0,000 | -0,362 |
| COUNT-EPISODE | 55,268 | 4 | 0 | 0,078 | 0,000 | -0,483 |
| COUNT-BOTH | 55,268 | 4 | 0 | 0,078 | 0,000 | -0,483 |
| LEN-BAG-RAW | 54,916 | 25 | 28 | -0,715 | 0,000 | -0,229 |
| LEN-BAG-SINGLE | 54,988 | 25 | 27 | -0,617 | 0,000 | -0,442 |
| LEN-BAG-EPISODE | 54,988 | 25 | 27 | -0,617 | 0,000 | -0,542 |
| LEN-BAG-BOTH | 54,988 | 25 | 27 | -0,617 | 0,000 | -0,542 |
| FULL-RAW | 54,482 | 54 | 60 | -1,728 | 0,000 | -0,397 |
| FULL-SINGLE | 54,754 | 46 | 48 | -1,325 | -0,017 | -0,302 |
| FULL-EPISODE | 54,939 | 19 | 20 | -0,697 | -0,371 | -0,450 |
| FULL-BOTH | 54,996 | 17 | 17 | -0,569 | -0,374 | -0,321 |
| ROT-RAW | 54,367 | 50 | 58 | -1,614 | 0,000 | 0,000 |
| ROT-SINGLE | 54,639 | 47 | 51 | -1,324 | 0,048 | 0,000 |
| ROT-EPISODE | 54,960 | 22 | 23 | -0,657 | -0,191 | 0,000 |
| ROT-BOTH | 54,960 | 22 | 23 | -0,657 | -0,191 | 0,000 |

2019NovDec (1335 heures)

| Bras | BAcc % | Réparations | Dégradations | Borne inf. vs LAST (pp) | vs RAW (pp) | vs ROT (pp) |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 57,019 | 0 | 0 | 0,000 | 0,000 | 0,000 |
| COUNT-RAW | 57,022 | 1 | 1 | -0,149 | 0,000 | -0,011 |
| COUNT-SINGLE | 57,022 | 1 | 1 | -0,149 | 0,000 | 0,216 |
| COUNT-EPISODE | 57,022 | 1 | 1 | -0,149 | 0,000 | -0,026 |
| COUNT-BOTH | 57,022 | 1 | 1 | -0,149 | 0,000 | -0,026 |
| LEN-BAG-RAW | 55,901 | 23 | 39 | -1,905 | 0,000 | -1,000 |
| LEN-BAG-SINGLE | 55,901 | 23 | 39 | -1,905 | 0,000 | -1,045 |
| LEN-BAG-EPISODE | 55,901 | 23 | 39 | -1,905 | 0,000 | -1,317 |
| LEN-BAG-BOTH | 55,901 | 23 | 39 | -1,905 | 0,000 | -1,317 |
| FULL-RAW | 56,341 | 44 | 53 | -1,693 | 0,000 | -0,314 |
| FULL-SINGLE | 56,333 | 33 | 42 | -1,441 | -0,630 | -0,234 |
| FULL-EPISODE | 56,359 | 7 | 16 | -1,239 | -0,824 | -0,373 |
| FULL-BOTH | 56,506 | 7 | 14 | -1,049 | -0,681 | -0,141 |
| ROT-RAW | 56,141 | 40 | 52 | -1,785 | 0,000 | 0,000 |
| ROT-SINGLE | 56,128 | 33 | 45 | -1,589 | -0,615 | 0,000 |
| ROT-EPISODE | 56,441 | 10 | 18 | -1,199 | -0,525 | 0,000 |
| ROT-BOTH | 56,441 | 10 | 18 | -1,199 | -0,525 | 0,000 |

FULL-BOTH écarte 80/114 et 76/97 changements par rapport à LAST, ramenant le score de 54,482 à 54,996 % puis de 56,341 à 56,506 %. Toutefois, les bornes appariées vs LAST restent négatives (−0,569 et −1,049 pp), comme vs brut et vs ROT. La suppression d'un épisode n'est pas réductible à la suppression d'une origine : 47/59 cellules FULL stables par épisode, 52 par origine et 46 par les deux ; les ensembles ne sont pas inclus l'un dans l'autre. Le témoin ROT bénéficie aussi du filtrage. COUNT conserve 4 réparations sans dommage puis 1/1 : résultat déjà rencontré. Un certificat combinatoire de stabilité TRAIN ne garantit donc pas un avantage chronologique. Les groupes de fenêtres chevauchantes ne sont pas des observations indépendantes. Les bornes sont exploratoires, bootstrap circulaire 24 h, pas de test indépendant. CUT 55,308 % uniquement descriptif, non apparié. Réserve 2022–26 fermée ; aucun seuil retuné.
