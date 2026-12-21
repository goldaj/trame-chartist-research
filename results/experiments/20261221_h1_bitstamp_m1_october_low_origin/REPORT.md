# Le bas divergent est porté par une minute sans volume
 
[Protocole avant test](PROTOCOL.md) · [Code](check.py) · [Agrégats](aggregate.json).
 
Le **22 octobre 2018, 09:00 UTC**, le minimum minute divergent est atteint **uniquement à volume nul**. Les 52 minutes à volume positif retrouvent le bas horaire natif ; le minimum des clôtures minute ne le retrouve pas.
 
| Critère | Bas natif retrouvé | Haut natif retrouvé |
| --- | ---: | ---: |
| Toutes les minutes | 47/48 | 48/48 |
| Minutes à volume positif | 48/48 | 48/48 |
| Clôtures minute seules | 20/48 | 22/48 |
 
Le filtre volume positif ne détériore aucun des autres bas ni hauts du lot. Deux lectures identiques du cache exact (`python check.py DOSSIER_RACINE`), aucun appel d’API. Il s’agit d’un seul cas diagnostiqué sur ce lot, pas d’une preuve d’un mécanisme général de Bitstamp. Conserver les minutes sans volume dans la grille ; ne pas modifier la définition des témoins figés tant que cette convention d’extrêmes n’a pas été vérifiée hors lot. Aucun score prédictif et réserve fermée.
