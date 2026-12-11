# GRAM — trois demandes par paire sont incompatibles ensemble

1 199 clôtures sur 65 536 mots (1,83 %). Le critère de faisabilité égale le dénombrement entier sur les 524 288 préfixes ; zéro fermeture sur les 256 mots sans demande. En effet, chaque demande de paire borne le maximum du joueur absent : les trois plafonds doivent être non négatifs et leur somme atteindre le budget. Les deux tests gelés suffisent.

Avec champs demande bas et alimentation haut dans chaque symbole, `[3,0,1,0,1,0,0,0]` ferme à cinq : chacune des trois paires réclame 1, budget 1, et il faudrait couvrir 3 unités au lieu des 2 possibles en comptant les paires. `[3,1,1,0,0,0,0,0]` possède le même inventaire, mais rate la fenêtre parce que le conflit arrive trop tôt. Pas de test BTC. [Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/gram_pair_claims.js) · [Mesures](metrics.json).
