# GRAM : les deux signes distinguent les inversions, le mouvement net reste ambigu

Cas **certifiés sans choisir de décodeur**, sur 27 :

| Quantité reconstruite | Signes séparés (9 symboles) | Somme exacte (5 symboles) |
|---|---:|---:|
| Inversion des signes | 27 | 6 |
| Signe du mouvement net | 17 | 27 |
| Mouvement net exact | 9 | 27 |
| Croissance exacte par rapport à la donnée révisée | 13 | 0 |

La meilleure reconstruction descriptive par classe donne respectivement 27/23/19/21 avec les deux signes, contre 20/27/27/9 avec la somme, pour les lignes ci-dessus. Il n'y a pas de meilleur token pour toutes les tâches. Pour un token conditionné à l'identification d'une inversion, préférer les deux signes ; pour une direction nette, les inversions rendent plusieurs cas indécidables. La comparaison fixe un **plafond** commun de neuf symboles, elle n'optimise pas un code à neuf symboles pour chacune des cibles. Résultat synthétique exhaustif, ni prédiction BTC ni série ni fit. Rejouer `python check.py`.