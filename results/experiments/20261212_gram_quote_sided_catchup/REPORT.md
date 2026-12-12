# GRAM — Le même histogramme ne dit pas si un côté rattrape l’autre

Sur **10 000 chemins** de quatre fourchettes, **40 000 préfixes inchangés**. Le codec émet 982 rattrapages et 376 changements dissociés ; 70 attendent une observation immobile intermédiaire. Parmi les 147 histogrammes de signes, **18** donnent plusieurs suites possibles (1 450 chemins concernés). La règle porte donc sur la syntaxe des changements, pas seulement la quantité de cotations ou un champ de plus sur le même histogramme.

Exemple : [0,0] → [0,1] → [1,1] → [2,2] produit un rattrapage au passage [1,1], après un changement de la vente seulement puis de l’achat seulement. Le chemin [0,0] → [0,1] → [1,2] → [2,2] contient les mêmes trois types de transition mais n’émet aucun rattrapage : le changement sur les deux côtés a remis l’état à zéro. L’événement n’est visible qu’à la seconde observation. Le mécanisme décrit un trajet discret, pas une exécution réelle ni le déséquilibre de tailles d’ordres.

À tester seulement avec cotations qualifiées, après les témoins simples du [pilote H1](../20261212_h1_quote_sidedness_pilot_design/PROTOCOL.md), à mêmes origines et compte d’événements apparié. [Protocole](PROTOCOL.md), `node check.js`, aucun prix ni score.
