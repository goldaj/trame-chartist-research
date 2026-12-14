# GRAM · Le moment cesse d’être un alias à partir de douze pas

[Protocole](PROTOCOL.md) · [Code](check.js) · [Métriques](metrics.json)

Avec pas ±1/±2, une seule traversée, ouverture du côté positif puis saut négatif, le maximum exact du moment reste **strictement négatif de 4 à 11 pas**. À huit pas il vaut −12, comme le signe de premier saut dans les fixtures courtes ; à onze, −4. Le premier moment positif **et** le premier zéro deviennent possibles à **douze pas**. Par exemple `+1,−2,−2,−2,−2,+2,+2,+1,+1,−1,+1,+1` donne un moment +4 malgré le saut négatif. Le contrôle de zéro conserve les valeurs de moment accessibles, pas seulement leur maximum.

Justification du calcul : à durée fixée, tout préfixe de même niveau et même état de traversée dispose des mêmes continuations et du même coût futur, donc conserver le meilleur moment ne perd aucun maximum. Les parcours optimaux sont rejoués pour vérifier zéro final et unique changement de côté. Ce résultat borne le choix d'une fenêtre : à huit pas, tester d’abord le premier saut sur les cas simples ; douze pas permettent un signal distinct mais sans fréquence ni performance de marché établies. Rejouer : `node check.js`.