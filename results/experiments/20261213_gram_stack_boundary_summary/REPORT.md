# GRAM — Ce que le token multi-échelle doit retenir du bord

Le résumé « fermetures requises dans l’ordre + ouvertures restantes dans l’ordre + conflit interne » conserve exactement le verdict d’une lecture directe sur **4 096** mots. La fusion restitue le même résumé sur **20 480** coupes en deux blocs et **40 960** coupes en trois blocs, dans les deux parenthésages. Renommer globalement les types ne change aucun verdict. Inventaire : 40 mots complets, 368 incomplets sans conflit, 3 688 invalides.

À durée strictement identique (2–2–2), les histogrammes par bloc mélangent les verdicts dans **162/1 000** paniers (788 mots). Même le meilleur décideur connaissant la distribution uniforme mais privé de l’ordre se trompe sur **248/4 096 mots (6,05 %)** au minimum, en exactitude ordinaire à trois classes. Ce n’est ni une précision équilibrée ni un score BTC.

Le bénéfice est la composition exacte d’un parseur, pas une compression universelle : le nombre de symboles non appariés peut croître avec la longueur du bloc. Un plafond doit être traité comme troncature ou ambiguïté explicite, non comme absence d’information de bord. Pour TRAME, tester ensuite si une version bornée préserve les frontières et bat un témoin à même durée, même contenu local et même budget de décisions. Aucun ajustement, aucune donnée de marché ni réserve ouverte.

[Protocole préalable](PROTOCOL.md) · [Code](check.py). Deux exécutions identiques : `python check.py`.
