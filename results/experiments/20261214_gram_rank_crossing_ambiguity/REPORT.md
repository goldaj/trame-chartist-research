# GRAM · Les croisements ambigus exigent un signe d’intervalle assumé

[Protocole](PROTOCOL.md) · [Code](check.js) · [Résultats et contre-exemple](metrics.json)

Pour trois canaux renversant leur classement entre deux observations, les deux écritures adjacentes minimales 121 et 212 produisent **la même matrice** si les trois signes sont pris identiques. Avec signe positif, elle vaut `[[0,1],[-1,0]]` ; avec signe négatif, elle vaut `[[0,-1],[1,0]]`. Produit à gauche et à droite par des contextes fixés, cet accord d’ordre ne disparaît pas (0 désaccord sur 441 contextes courts). En revanche, changer le signe commun oppose les polarités dans 280 contextes.

Si tous les signes internes sont inconnus, les 16 paires chemin × signes donnent 10 matrices distinctes avant contexte. **Aucune polarité robuste sur les 441 contextes** : 401 admettent même les deux polarités strictement opposées. Un ordre de parcours et des signes inconnus ne se récupèrent donc pas à partir du rang final.

Suite testable : une seule règle peut signer le déplacement observé à l’échelle de l’intervalle et encoder les deux ordres minimaux de façon identique ; c’est une convention définie par le prévisionniste, pas une reconstruction des croisements. Les allers-retours invisibles de longueur supérieure ne sont pas couverts. Séparer variante canonique d’intervalle, version stricte et témoin d’inventaire avant tout essai. Aucun prix, aucun label ni score.
