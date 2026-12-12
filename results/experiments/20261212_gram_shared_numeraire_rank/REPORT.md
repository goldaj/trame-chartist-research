# Le risque de numéraire doit bouger ETH et PAXG ensemble

[Protocole](PROTOCOL.md) · [Code](check.js) · `node check.js`. Sur deux heures synthétiques, ETH et PAXG lus séparément « pourraient » tous deux avoir un corps nul aux deux heures. Mais cette combinaison exigerait deux taux de conversion différents à une même heure. En imposant une seule variation USDT/USD par heure, **toutes les réalisations conservent le rang deux**, alors que le témoin indépendant déclare le motif fragile.

**375 cas** sur la grille fixée ; dans **100** le produit des signes indépendants ajoute au moins une combinaison irréalisable. Les points où un signe change et un point intérieur par intervalle suffisent, car les signes sont constants entre ces points. Cette vérification protège d’un faux rejet, mais ne rend pas les trois sources économiquement indépendantes.

Préparer un test de sensibilité séparé avec un taux USD effectivement observable ou des bornes justifiées sur sa variation. Ne jamais présenter les unités de fixture comme des points de base du marché ni réajuster le candidat J+1 gelé après lecture des cibles. Aucun score ni cours de marché.