# GRAM · Il faut dix pas pour deux boucles d’aire égale à durées différentes

Une boucle de surface non nulle sur le carré a au moins quatre pas et une longueur paire. Deux durées différentes demandent donc au moins **4 + 6**. Vérification exhaustive : **640** mots ferment au pas 10 sur **1 048 576**, **320** dans chaque ordre de durée. Chaque boucle occupe une case algébrique (aire doublée ±2), rotation invariante et réflexion changeant le signe. Autoriser des durées égales rend possibles **32** fermetures dès le pas 8. Aucun effet d’extension après la première clôture.

Deux exécutions identiques, aucun marché. Le mécanisme est impossible sur une fenêtre de neuf lettres ou moins ; son support réel dépend du reste du contexte. [Protocole](PROTOCOL.md) · [Code](minimum.js) · [Métriques](metrics.json)
