# GRAM : la même variance ne signifie pas la même information

Sur les 25 mots formés par deux relations d’intervalles, un codage à 25 indicatrices et mots équiprobables donne une covariance centrée `I/25 − 11ᵀ/625`. Elle a 24 valeurs propres égales à 0,04 et une nulle. Dans cette fixture, aucun des 24 axes non constants n’est mieux classé par variance.

Deux projections orthonormées de **quatre dimensions** en retiennent donc la même fraction (**16,67 %**) et ont la même erreur de reconstruction des indicatrices (**0,80**). Pourtant l’axe d’orientation des deux relations est entièrement orthogonal aux quatre champs marginaux (erreur quadratique 0,32 sur cette requête). Le témoin qui utilise cet axe en remplacement d’un champ matériel a une erreur numérique nulle sur l’orientation. Ce témoin **connaît la question synthétique**, donc ne doit pas être interprété comme une découverte non supervisée, ni comme conservation parfaite des autres propriétés.

Pour le futur [token conjoint des intervalles](../20261215_gram_interval_lossless_joint_symbol/REPORT.md), la compression doit distinguer fidélité de la reconstruction et présence d’une interaction dans le sous-espace que voit la régression. Là où des axes sont à égalité, une PCA aveugle peut retenir ou perdre arbitrairement l’orientation. Tester axes et objectifs sur TRAIN, puis évaluer séparation et pouvoir prédictif hors échantillon à même dimension. Ici, distribution uniforme construite ; fréquence et stabilité réelles à déterminer, aucun score de marché.

[Protocole](PROTOCOL.md), [fixtures et code](check.js) (`node check.js`), [métriques](metrics.json). Produit de Gram, centrage et projections vérifiés ; aucune réserve ouverte.
