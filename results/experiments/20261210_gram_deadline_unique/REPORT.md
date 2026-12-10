# GRAM · APPARIEMENT-UNIVOQUE

Sur 1 679 616 mots synthétiques, 655 878 peuvent fermer au moins une fois avec un appariement. Parmi eux, **327 376** ont une solution unique à la première coupe, **11 316** en ont une plus tard et **317 186** n’en ont jamais à l’intérieur des huit positions. Un choix au plus proche peut être déterministe sans que les paires soient forcées. Par exemple `0 0 3 4 3 0 2 3` a plusieurs appariements aux préfixes 4 et 6, mais un seul à 8. Le premier préfixe unique est une frontière différente de la première solution quelconque, sans regarder au-delà de la frontière.

Rejouer : `node research/trame_parallel/gram_deadline_unique.js`. Deux sorties identiques. Prochain transfert possible : tester l’unicité via un cycle alternant plutôt que compter les appariements sur les fenêtres longues. Aucun score de BTC.
