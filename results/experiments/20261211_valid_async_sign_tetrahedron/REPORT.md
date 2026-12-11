# VALID — Une matrice admissible peut rester impossible pour trois signes

Pour trois signes simultanés, les produits AB, AC et BC ne peuvent prendre que quatre états, chacun ayant produit total +1. Les quatre poids se calculent exactement à partir des trois moyennes ; la faisabilité équivaut à leur non-négativité. Cela implique l’admissibilité de la matrice de Gram, mais la réciproque est fausse. Sur **74 088** configurations d'effectifs (2–8) et de sommes par paire, **6 216** passent le test du déterminant tout en étant irréalisables, dont **273** à trois moyennes positives. Premier budget total qui produit un tel contre-exemple dans cette grille : **10** observations. Exemple entièrement positif : (1/3, 3/5, 6/8), avec un poids négatif.

La représentation du marché ne doit pas interpréter une apparente compatibilité matricielle comme une garantie de synchronie. L’alternative testable est de mesurer exactement les quatre poids sur un support désynchronisé et de comparer au témoin avec toutes les voies observées aux mêmes heures. Aucun fit ici.

[Protocole](PROTOCOL.md) · [Métriques et exemple](METRICS.json) · [Code](../../../research/trame_parallel/valid_async_sign_tetrahedron.js).
