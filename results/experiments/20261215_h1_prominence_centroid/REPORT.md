# H+1 · Situer les sommets et les creux ne donne pas un gain stable

L'encodeur distingue le **relief** d'un sommet ou creux (par rapport aux fonds voisins) de **sa position** à l'intérieur de l'heure déjà observée. Le miroir conserve le relief, mais inverse les deux positions pondérées. La question est de savoir si situer ces reliefs aide plus que mesurer leur taille ou dater les extrêmes ordinaires.

| Précision équilibrée sur mêmes origines | 2020, 8 760 h | 2021, 8 759 h |
|---|---:|---:|
| CUT | 56,82 % | **53,81 %** |
| CUT + relief sans ordre | 56,89 % | 53,60 % |
| CUT + relief et ordre | **56,93 %** | 53,57 % |
| Même modèle, positions en miroir | 56,87 % | 53,53 % |
| Relief et positions des extrêmes globaux | 56,66 % | 53,32 % |

Le token ordonné gagne **+0,11 point** en 2020 [−0,06 ; +0,30], puis perd **−0,24 point** en 2021 [−0,41 ; −0,07] par blocs hebdomadaires. Il répare 45 puis 30 erreurs, mais en crée 36 puis 51. L'écart au témoin miroir est très faible sous le même modèle, et le Brier change de moins de 0,00003. Les deux champs d'ordre codent une différence vérifiable dans une courbe, pas un signal supplémentaire stable sur la suivante.

26 277 fenêtres TRAIN, 12 M5 observées, dernière clôture t−5 min. La fixture montre la conservation du relief par réflexion temporelle et l'inversion des positions ; modifier la suite ne modifie pas le token. Calcul de proéminence bornée, pas de résultat d'homologie persistante. Aucun réglage sur MONITOR ni réserve. Rejeu `python check.py <archive M1> <CUT> <lecteur duels H1>`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json).