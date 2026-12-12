# Un paquet peut certifier « rupture », mais pas « hausse » ou « baisse »

[Protocole](PROTOCOL.md) · [Code](check.js). Les sept profils possibles existent dans la grille **12 005 paquets/états**. Le calcul exact sur sous-ensembles donne le même masque que l'énumération des 24 ordres de chaque paquet.

| Issues de premier franchissement compatibles | Cas |
|---|---:|
| Aucune, et seulement aucune | 493 |
| Un seul signe certain | 6 036 |
| Un signe possible ou aucune | 2 228 |
| Haut ou bas, mais rupture certaine | **786** |
| Haut, bas ou aucune | 2 462 |

Dans **18** cas le dernier prix reste strictement à l'intérieur, mais **tous** les ordres franchissent une barrière. Exemple : départ 0, (−3,−3,+3,+3), clôture 0 ; le premier événement sort nécessairement, mais son signe est inconnu. En plus de l'état final et du « premier signe attesté », un token peut donc conserver **existence certaine, direction indéterminée**, plutôt que confondre ce cas avec « pas de rupture ».

Un sous-ensemble est atteignable sans rupture si l'on peut retirer un dernier élément et retrouver un sous-ensemble sûr, et si l'état après le dernier élément est intérieur. Pour n éléments le coût est O(n·2ⁿ), mémoire O(2ⁿ). Pour de grands paquets, utiliser la certification par les bornes du [contrôle précédent](../20261212_gram_atomic_packet_barrier/REPORT.md) et émettre « indéterminé » pour l'existence quand cette preuve ne suffit pas. Pas de calcul rétroactif d'une heure interne ; émettre à la clôture du paquet. Aucune lecture de marché, aucun score ni incrément du registre.