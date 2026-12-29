# Ensemble des codes de barrière sous incertitude de largeur

**Verdict : un ensemble exact prévient des faux certificats de stabilité, mais ne produit pas de gain directionnel robuste.** Protocole avant analyse `f0689e637ee238ff0276c8d37fbe18fa71be3300`; rectification arithmétique et fixture intérieure avant score `cdaaa0a6522abb895851c009294363fa0924a121` ([PREFLIGHT](PREFLIGHT.md)). 6 562 fixtures, 116 préfixes, deux replays identiques 8,95/8,89 s. 72 scores (24 replays, 48 nouveaux). CSV Bitstamp épinglé, réserve fermée.

| Fenêtre | Lecture | Origines avec >1 code | Code intérieur absent de la grille | Faux certificats END | Choix nominal modifié par fit partagé |
|---|---|---:|---:|---:|---:|
| 2015–2015 | real | 46 | 7 | 2 | 6 |
| 2015–2015 | rot | 64 | 6 | 1 | 8 |
| 2016–2016 | real | 60 | 6 | 2 | 26 |
| 2016–2016 | rot | 69 | 3 | 0 | 68 |
| 2017–2017 | real | 35 | 3 | 0 | 2 |
| 2017–2017 | rot | 67 | 4 | 0 | 1 |
| 2018–2018 | real | 57 | 2 | 0 | 11 |
| 2018–2018 | rot | 79 | 5 | 0 | 3 |
| 2019–2019 | real | 60 | 4 | 2 | 34 |
| 2019–2019 | rot | 67 | 6 | 1 | 18 |
| 2020–2021 | real | 119 | 8 | 1 | 47 |
| 2020–2021 | rot | 163 | 10 | 4 | 28 |

### Résultats

2015–2015 (365 jours)

| Bras | BAcc % | Réparations vs LAST | Dommages | Borne inf. vs LAST (pp) | vs RAW | vs ROT |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 44,059 | 0 | 0 | 0,000 | 0,000 | 0,000 |
| COUNT | 55,274 | 139 | 100 | 4,540 | 0,000 | 0,000 |
| real-RAW | 52,482 | 74 | 45 | 3,271 | 0,000 | 1,155 |
| real-END | 52,482 | 69 | 40 | 3,558 | -1,356 | 1,104 |
| real-ALL | 51,934 | 67 | 40 | 3,066 | -2,192 | 0,729 |
| real-SHARED-NOM | 50,870 | 68 | 45 | 2,046 | -2,856 | -1,962 |
| real-SHARED-ALL | 50,305 | 58 | 37 | 2,080 | -4,481 | -2,693 |
| rot-RAW | 48,944 | 48 | 31 | 0,616 | 0,000 | 0,000 |
| rot-END | 48,678 | 42 | 26 | 1,060 | -1,647 | 0,000 |
| rot-ALL | 48,678 | 42 | 26 | 1,060 | -1,647 | 0,000 |
| rot-SHARED-NOM | 50,572 | 52 | 29 | 2,265 | 0,806 | 0,000 |
| rot-SHARED-ALL | 50,572 | 47 | 24 | 3,090 | 0,059 | 0,000 |

2016–2016 (366 jours)

| Bras | BAcc % | Réparations vs LAST | Dommages | Borne inf. vs LAST (pp) | vs RAW | vs ROT |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 46,932 | 0 | 0 | 0,000 | 0,000 | 0,000 |
| COUNT | 54,954 | 118 | 94 | 2,702 | 0,000 | 0,000 |
| real-RAW | 51,804 | 105 | 88 | -1,166 | 0,000 | -3,319 |
| real-END | 51,493 | 99 | 84 | -1,154 | -1,356 | -2,083 |
| real-ALL | 51,493 | 98 | 83 | -0,880 | -1,372 | -1,779 |
| real-SHARED-NOM | 52,546 | 92 | 75 | 0,092 | -0,712 | -2,127 |
| real-SHARED-ALL | 51,914 | 85 | 71 | -0,376 | -2,166 | -0,167 |
| rot-RAW | 49,615 | 45 | 41 | -1,390 | 0,000 | 0,000 |
| rot-END | 48,178 | 31 | 32 | -1,967 | -3,931 | 0,000 |
| rot-ALL | 48,178 | 31 | 32 | -1,967 | -3,931 | 0,000 |
| rot-SHARED-NOM | 51,648 | 66 | 50 | -1,416 | -3,171 | 0,000 |
| rot-SHARED-ALL | 49,414 | 51 | 43 | -2,858 | -5,345 | 0,000 |

2017–2017 (365 jours)

| Bras | BAcc % | Réparations vs LAST | Dommages | Borne inf. vs LAST (pp) | vs RAW | vs ROT |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 53,403 | 0 | 0 | 0,000 | 0,000 | 0,000 |
| COUNT | 49,180 | 99 | 115 | -10,027 | 0,000 | 0,000 |
| real-RAW | 51,837 | 82 | 86 | -6,568 | 0,000 | -4,085 |
| real-END | 52,405 | 79 | 81 | -6,185 | -0,446 | -5,162 |
| real-ALL | 52,405 | 79 | 81 | -6,185 | -0,446 | -5,162 |
| real-SHARED-NOM | 51,730 | 81 | 85 | -6,516 | -0,730 | -4,382 |
| real-SHARED-ALL | 52,298 | 78 | 80 | -6,032 | -0,671 | -5,054 |
| rot-RAW | 51,470 | 66 | 66 | -5,744 | 0,000 | 0,000 |
| rot-END | 53,159 | 57 | 52 | -4,897 | -0,687 | 0,000 |
| rot-ALL | 53,159 | 57 | 52 | -4,897 | -0,687 | 0,000 |
| rot-SHARED-NOM | 51,700 | 67 | 66 | -5,387 | 0,000 | 0,000 |
| rot-SHARED-ALL | 53,051 | 58 | 53 | -4,646 | -0,480 | 0,000 |

2018–2018 (365 jours)

| Bras | BAcc % | Réparations vs LAST | Dommages | Borne inf. vs LAST (pp) | vs RAW | vs ROT |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 55,632 | 0 | 0 | 0,000 | 0,000 | 0,000 |
| COUNT | 51,347 | 40 | 55 | -7,594 | 0,000 | 0,000 |
| real-RAW | 47,964 | 79 | 106 | -12,844 | 0,000 | -14,947 |
| real-END | 50,467 | 78 | 96 | -9,938 | 0,904 | -10,882 |
| real-ALL | 50,467 | 78 | 96 | -9,938 | 0,904 | -10,882 |
| real-SHARED-NOM | 49,866 | 84 | 104 | -11,461 | 1,054 | -14,272 |
| real-SHARED-ALL | 51,284 | 80 | 95 | -9,512 | 1,776 | -10,533 |
| rot-RAW | 58,973 | 71 | 59 | -2,259 | 0,000 | 0,000 |
| rot-END | 57,360 | 57 | 51 | -3,257 | -2,731 | 0,000 |
| rot-ALL | 57,360 | 57 | 51 | -3,257 | -2,731 | 0,000 |
| rot-SHARED-NOM | 59,811 | 74 | 59 | -1,641 | 0,000 | 0,000 |
| rot-SHARED-ALL | 57,640 | 58 | 51 | -2,807 | -2,654 | 0,000 |

2019–2019 (365 jours)

| Bras | BAcc % | Réparations vs LAST | Dommages | Borne inf. vs LAST (pp) | vs RAW | vs ROT |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 48,995 | 0 | 0 | 0,000 | 0,000 | 0,000 |
| COUNT | 50,239 | 116 | 113 | -5,216 | 0,000 | 0,000 |
| real-RAW | 48,263 | 78 | 81 | -6,045 | 0,000 | -7,519 |
| real-END | 50,440 | 73 | 68 | -3,801 | 0,251 | -5,973 |
| real-ALL | 50,158 | 72 | 68 | -4,131 | -0,149 | -5,973 |
| real-SHARED-NOM | 48,280 | 90 | 93 | -7,114 | -2,060 | -9,886 |
| real-SHARED-ALL | 50,789 | 86 | 80 | -4,458 | 0,626 | -5,549 |
| rot-RAW | 50,541 | 101 | 95 | -3,797 | 0,000 | 0,000 |
| rot-END | 51,687 | 93 | 83 | -2,476 | -0,871 | 0,000 |
| rot-ALL | 51,405 | 92 | 83 | -2,818 | -1,194 | 0,000 |
| rot-SHARED-NOM | 52,120 | 111 | 99 | -2,478 | -0,236 | 0,000 |
| rot-SHARED-ALL | 51,605 | 103 | 93 | -3,003 | -1,381 | 0,000 |

2020–2021 (731 jours)

| Bras | BAcc % | Réparations vs LAST | Dommages | Borne inf. vs LAST (pp) | vs RAW | vs ROT |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 57,362 | 0 | 0 | 0,000 | 0,000 | 0,000 |
| COUNT | 52,992 | 99 | 133 | -7,871 | 0,000 | 0,000 |
| real-RAW | 49,254 | 150 | 204 | -12,309 | 0,000 | -2,879 |
| real-END | 50,308 | 143 | 189 | -11,160 | -0,124 | -2,627 |
| real-ALL | 50,308 | 143 | 189 | -11,160 | -0,124 | -2,602 |
| real-SHARED-NOM | 50,709 | 150 | 193 | -10,915 | -0,159 | -2,116 |
| real-SHARED-ALL | 51,089 | 138 | 177 | -10,394 | 0,072 | -1,864 |
| rot-RAW | 49,192 | 151 | 201 | -11,726 | 0,000 | 0,000 |
| rot-END | 49,894 | 131 | 176 | -10,767 | -0,620 | 0,000 |
| rot-ALL | 49,919 | 130 | 175 | -10,771 | -0,567 | 0,000 |
| rot-SHARED-NOM | 49,823 | 146 | 190 | -11,344 | -0,632 | 0,000 |
| rot-SHARED-ALL | 50,173 | 125 | 167 | -10,648 | -0,813 | 0,000 |

Des codes réels intérieurs absents des trois largeurs apparaissent sur 30 origines, et 7 faux certificats END ; pour ROT, 34 et 6. Un faux certificat ne change pas forcément la décision finale si le repère choisit déjà la même classe. La méthode exacte est préférable pour décrire l'ambiguïté d'un code ; la pondération uniforme des codes possibles n'est pas une distribution de probabilité de la vraie largeur.

2020/21 : REAL-SHARED-ALL 51,089 contre RAW49,254 (borne +0,072 pp) mais LAST57,362 (138R177D, borne −10,394 pp) et pas de gain robuste contre rotation. 119/731 origines ont plusieurs codes, 8 ont un code intérieur absent ; une seule fausse unanimité END selon table nominale, score END=ALL à l'arrondi. Changer la table seule déplace 47 décisions nominales. En 2015, RAW et ALL dépassent LAST avec bornes positives, mais COUNT55,274 est supérieur et pas de transport. En 2018, ROT-SHARED-NOM 59,811 %, témoin négatif, borne −1,641 vs LAST : chiffre proche de 60 non prédictif. Aucun seuil retuné, TWIN gelé descriptif, aucune promotion. Ni les marges ni les contacts ne prouvent une incertitude instrumentale de prix ; il s'agit d'une perturbation de définition de token.
