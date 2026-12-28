# Optimisation directe de l'exactitude équilibrée sur alphabet fini — H+1
Protocole 758ff70bdbad67f0f8ac148a00cfba591e1cd398. 6400 tables synthétiques vérifient l'optimum par cellule contre énumération de toutes les règles. 8749 TRAIN, deux DEV 1453 heures, 6 bras /12 évaluations ; 16 250 candidats entiers **sélectionnés en TRAIN uniquement**, pas 16 250 backtests. 
 
| Mémoire | Candidats entiers | Signatures distinctes | BA max TRAIN entier | BA max TRAIN table libre | Mots différents de LAST (table libre) |
|---:|---:|---:|---:|---:|---:|
| 3 | 625 | 104 | 56,202 % | 56,202 % | 0 |
| 5 | 15625 | 5948 | 56,202 % | 56,314 % | 1 |
| 8 | — | — | — | 58,646 % | 60 |

**Optimum du témoin LAST en TRAIN : 56,202 %.** Avec trois signes, l'optimum de toute table libre et du séparateur entier est exactement LAST. Avec cinq, la table libre gagne 0,112 pp TRAIN via un seul mot, mais le meilleur séparateur entier reste LAST. Même la table libre sur huit signes, qui optimise après connaissance de toutes les étiquettes TRAIN, atteint seulement 58,646 % sur ce TRAIN, avec 60/256 mots différents. Cela n'est pas une borne sur la population ou un nouveau test indépendant, mais une borne empirique sur la représentation à ces huit signes, tous présents en TRAIN.
 
| Bras gelé après TRAIN | Août–sept. BA | Nov.–déc. BA | Changements vs LAST | Bornes delta vs LAST (pp) |
|---|---:|---:|---:|---:|
| LAST | 54,907 % | 57,060 % | 0/0 | 0,000 / 0,000 |
| LOOKUP3 | 54,907 % | 57,060 % | 0/0 | 0,000 / 0,000 |
| INT3 | 54,907 % | 57,060 % | 0/0 | 0,000 / 0,000 |
| LOOKUP5 | 54,759 % | 56,214 % | 60/69 | -0,986 / -1,954 |
| INT5 | 54,907 % | 57,060 % | 0/0 | 0,000 / 0,000 |
| LOOKUP8 | 54,116 % | 53,661 % | 367/346 | -2,688 / -5,256 |

LOOKUP5 perd 4 puis 13 prévisions nettes. LOOKUP8 54,116/53,661 % vs LAST54,907/57,060, −13/−50 nettes, bornes−2,688/−5,256 pp. INT3/5 et LOOKUP3 demeurent exactement LAST. **Conclusion : changer l'objectif de log-loss vers optimisation directe BA ne suffit pas à lever le plafond de ces mots binaires.** Il faut une information prédictive différente ou une relation stable, et pas un modèle plus complexe donnant la même décision. Aucun 60 % confirmé, aucun retuning.
 
Les signatures sont des ensembles exacts de décisions sur tout alphabet fini ; une multiplicité de coefficients peut correspondre à la même signature. Pas de masque, poids, prévisions individuelles ou prix publiés. Pas de NLL pour décisions seules. Reproduire `python run.py` avec archives H1 natives et hashes dans runner. Recherche historique personnelle non commerciale, CUT non apparié, réserve fermée.
