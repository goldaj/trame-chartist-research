# H+1 · Réaligner l’horloge ne sauve pas l’ajout M1/M5 à la porte LATTICE

43 800 origines communes. CUT 55,714 %. La tête H1 seule (55,754 %) a exactement les mêmes probabilités avant et après correction. La porte choisit les fenêtres selon les échelles fines, sans utiliser leurs autres champs.

| Horloge | Porte seule | Fusion | Effet de rajouter les champs fins (IC par mois) | Corrigées / ajoutées vs porte |
|---|---:|---:|---:|---:|
| Ancienne, M1 en avance de 59 min sur H1 | 55,667 % | 55,621 % | −0,046 pt [−0,138 ; +0,050] | 212 / 224 |
| Clôtures alignées | 55,716 % | 55,579 % | **−0,138 pt [−0,251 ; −0,021]** | 275 / 328 |

Sur les 724 décisions qui changent entre les deux fusions : 351 deviennent correctes, 373 deviennent fausses. La différence de fusions est −0,042 point [−0,143 ; +0,063]. **L'interaction horloge×ajout des champs** est −0,091 point [−0,197 ; +0,031], donc son signe n'est pas établi. Le Brier aligné est 0,245688 en fusion contre 0,245642 à porte seule. La porte seule ne démontre pas non plus une amélioration fiable sur CUT (seulement +0,002 point après affichage).

Ce contrôle utilise les ajustements historiquement effectués dans chaque convention : ce n'est pas l'effet causal d’un décalage sur un modèle gelé. Ne pas chercher à choisir les fins M1/M5 à partir de ces résultats. La synchronisation est nécessaire au test, pas suffisante pour faire gagner ce type de fusion.

[Protocole avant calcul](PROTOCOL.md) · [Code](replay.py) ; deux replays identiques, aucun ajustement, prix ou résultat individuel, réserve fermée.
