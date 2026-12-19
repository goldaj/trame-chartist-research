# Déceler un vrai gain à dates appariées : les décisions qui changent comptent
[Protocole](PROTOCOL.md) · `node design.js` · sorties identiques. Test binomial exact apparié, méthode décrite par [Fagerland et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3716987/). Il mesure ici la capacité à détecter une amélioration, non à valider un niveau absolu de 60 %.

| Origines hypothétiques | Couverture nominale | Décisions modifiées | Minimum de corrections (α=5 %) | Gain observé minimal, points | Puissance si vrai +1 pt | Puissance si vrai +2 pts |
|---:|---:|---:|---:|---:|---:|---:|
| 730 | 2,00 % | 15 | 12 | 1,23 | 43,75 % | 100,00 % |
| 730 | 5,00 % | 37 | 24 | 1,51 | 32,89 % | 79,69 % |
| 730 | 10,00 % | 73 | 45 | 2,33 | 15,30 % | 43,67 % |
| 730 | 20,00 % | 146 | 84 | 3,01 | 12,80 % | 29,80 % |
| 17 520 | 2,00 % | 350 | 191 | 0,18 | 100,00 % | impossible |
| 17 520 | 5,00 % | 876 | 463 | 0,29 | 100,00 % | 100,00 % |
| 17 520 | 10,00 % | 1752 | 911 | 0,40 | 99,46 % | 100,00 % |
| 17 520 | 20,00 % | 3504 | 1802 | 0,57 | 90,13 % | 100,00 % |

À taille quotidienne comparable, un vrai point de gain donne environ **33 %** de chances de détection à 5 % de couverture, contre **13 %** à 20 %. Cela suppose le même gain moyen, donc une précision plus forte aux petites couvertures. Ce n'est pas un argument pour choisir la couverture après avoir vu les résultats. À 17 520 origines et 2 % nominal, K=350 après arrondi, donc +2 points exacts dépassent le maximum 350/17 520 ; la case est notée impossible plutôt qu'arrondie à une puissance de 100 %.

Avec classes équilibrées, BA = proportion correcte et le gain vaut (corrections − dommages)/N. Avec classes déséquilibrées ou effets asymétriques, il faut pondérer séparément. La dépendance temporelle, le groupement des bascules ou la sélection sur plusieurs variantes rendent ce banc **optimiste** s’ils diminuent le nombre effectif de cas. Un test préspécifié en blocs et une cohorte intacte restent indispensables. Aucune prévision, aucun score nouveau, aucune lecture de données réservées.
