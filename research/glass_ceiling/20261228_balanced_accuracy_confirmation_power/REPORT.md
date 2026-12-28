# Puissance synthétique d'une confirmation de BA à 60 %

Aucun cours, aucun fit, aucun test de réserve. Modèle artificiel de deux binomiales indépendantes avec classes de tailles fixées. 972 vérifications directes de double somme, 108 scénarios, deux exécutions identiques. [Protocole avant résultat](PROTOCOL.md), [code](run.js), [agrégats](metrics.json).

La BA = moyenne de deux rappels. Sous l'hypothèse d'indépendance, chaque indicatrice correcte contribue un poids 1/(2n_classe). La somme des carrés de leurs amplitudes vaut (1/n0+1/n1)/4. Hoeffding implique une marge unilatérale conservatrice e=sqrt(log(20)·(1/n0+1/n1)/8). Le passage hypothétique est BA observée ≥0,6+e. La puissance est évaluée numériquement par masse binomiale de X0 multipliée par la queue de X1 au seuil correspondant. Cette méthode n'est **pas** le protocole TRAME par blocs et ne le remplace pas.

## Cas synthétique presque équilibré, rappels égaux

| N | BA empirique requise (%) | Passage si vraie BA=60 % | vraie BA=62 % | vraie BA=65 % |
|---:|---:|---:|---:|---:|
| 500 | 65,473 | 0,572 | 5,274 | 40,907 |
| 731 | 64,527 | 0,623 | 8,136 | 61,278 |
| 1462 | 63,201 | 0,654 | 17,908 | 92,874 |
| 3650 | 62,026 | 0,640 | 49,374 | 99,992 |
| 10000 | 61,224 | 0,614 | 94,469 | 100,000 |
| 15000 | 60,999 | 0,630 | 99,427 | 100,000 |

À 731 observations indépendantes, une vraie BA de 62 % ne passerait ce critère conservateur qu'environ 8,14 % du temps ; à 1 462 observations 17,91 %. Une vraie BA de 65 % a une puissance de 61,28 % puis 92,87 %. Sous BA vraie 60 %, aucun scénario ne dépasse 0,654 % de passage, inférieur au plafond théorique 5 % et illustrant le caractère conservateur. L'écart entre raw et BA peut venir des tailles de classes et rappels : dans le cas 45/55 avec 77 %/47 %, la BA vraie est 62 %, alors que l'exactitude brute attendue est proche de 60,5 %. Le fichier conserve aussi les rappels opposés et les classes inégales. Un arrondi flottant à ~1+7e-16 est numériquement interprété comme 1.

On ne peut pas convertir les 731 journées historiques en N indépendant, ni tirer de ce tableau un seuil de validation réel. Des dépendances, réutilisations de DEV et sélections parmi variantes peuvent rendre l'argument d'indépendance invalide. Comparer les tailles effectives et les blocs sur protocole intact, pas changer les critères après les résultats. Ceci ne prouve aucune limite de prédictibilité ni le nombre exact de jours requis en pratique.
