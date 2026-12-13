# GRAM · Le premier franchissement n’a pas toujours une cause ni une date certaines

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). **4 096 mots**, deux paquets de trois lettres ; résultat exact obtenu par sous-ensembles et vérifié par toutes les permutations. Aucun journal de préfixe n'a changé après ajout du deuxième paquet. Le premier exemple de test initial contenait un total de +3 et ne prouvait pas l'optionalité ; corrigé en `−2,+2,+2` avant mesure, sans changer l'algorithme ni le protocole.

| Question distincte | Mots |
|---|---:|
| La sortie est certaine | 2 620 |
| Sortie et côté sont certains | 2 464 |
| Sortie, côté et paquet du premier franchissement sont certains | 1 702 |
| Sortie possible, pas certaine | 1 344 |
| Sortie impossible | 132 |
| Les deux côtés sont possibles (avec ou sans sortie garantie) | 246 |

La somme par paquet ne manque **aucune sortie garantie** dans ce banc, mais marque **encore ouverts les 1 344 cas optionnels** sans en révéler l’ambiguïté. Lire l’ordre de saisie comme réel transforme 692 de ces cas optionnels en événements apparemment certains. Exemple : premier paquet `{−2,−2,+2}` suivi de `{+1,+2,+2}`. Si les deux −2 arrivent d'abord, la première sortie est en bas ; l’ordre `−2,+2,−2` maintient le premier paquet ouvert et le deuxième finit par sortir en haut. Le total seul sélectionne le haut sans dire que le bas était aussi possible.

**Décision.** Garder cause, paquet et caractère certain/possible comme champs distincts plutôt que dater à l’exécution près. Tester ensuite si ce type de frontière apporte de l'information à l’horizon H+1, en séparant ordre des IDs et paquets d’horodatage. Test synthétique seulement, aucune prévision.
