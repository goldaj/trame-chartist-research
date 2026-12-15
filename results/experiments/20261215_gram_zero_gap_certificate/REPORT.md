# GRAM · Séparer zéro observé et trou donne 1 163 certificats synthétiques de plus

Sur 4 096 suites, l'alphabet à quatre états certifie le signe exact dans **1 491 cas (36,40 %)** contre **328 (8,01 %)** si zéro et trou sont aliasés, sans aucun faux certificat. Remplir les trous par zéro annonce un signe dans 2 605 cas où il n'est pas garanti (64 %, arrondi) : ce sont des faux certificats, pas 2 605 inversions effectivement observées. Le témoin à somme et nombre de trous préservés donne les mêmes certificats, donc il ne s'agit pas d'information d'ordre.

Collision : (+1,0) certifie une hausse ; (+1,?) ne sait pas séparer hausse et égalité avec incréments bornés à ±1. Si la borne n'est pas garantie indépendamment, l'intervalle ne peut pas être utilisé pour certifier. L'alphabet binaire fixe peut encore coder les quatre symboles avec 2 bits par symbole (contre 2 aussi pour trois symboles) ; aucune mesure de compression de marché, ni de prédiction. Rejeu : `python check.py`.
