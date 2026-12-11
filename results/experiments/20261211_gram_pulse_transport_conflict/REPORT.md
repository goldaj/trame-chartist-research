# GRAM — Déplacer moins d’impulsions ou les déplacer moins loin

Deux relectures identiques. **2 424/4 096** fenêtres ferment, de longueur 6 à 12 ; aucun changement après troncature du futur. Avec `000000010011`, on peut minimiser en même temps le nombre de signes 1 déplacés et leur trajet total. Avec `000000010101`, mêmes durée, trois signes 1 et mêmes optima (un déplacement ou deux pas au total), mais le bloc optimal au nombre commence à 7 ou 9, celui au trajet commence à 8. Aucun compromis ne réalise les deux minima.

La frontière dépend de l’ordre des impulsions, pas uniquement de leur fréquence ni des valeurs des deux optima. Le support synthétique est assez large pour tenter un pilote, à contrôler contre la seule durée, les deux minima, la fréquence et un flux décalé sans futur. Aucun score de marché.
