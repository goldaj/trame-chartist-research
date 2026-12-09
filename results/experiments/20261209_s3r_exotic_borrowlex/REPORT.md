# H1-913 · BORROWLEX

**Emprunter une syntaxe à ETH/BTC ne fait pas mieux que les témoins sur BTC/USD.** Il ne s’agit pas de fusionner les courbes : les seuls objets issus d’Ethereum sont les six règles de fusion de lettres. Chaque lettre conserve direction et amplitude par rapport aux huit heures précédentes. Le dictionnaire est appris sur 4 100 transitions communes en janvier–juin 2020, sans résultat directionnel. La tête BTC est ajustée ensuite, sur 4 310 autres origines en juillet–décembre. Tests sur 8 603 heures communes de 2021.

| Dictionnaire pour lire la courbe BTC/USD | Mots doubles par fenêtre (moyenne) | Précision équilibrée |
|---|---:|---:|
| Aucun, simples lettres | — | 53,804 % |
| Appris sur BTC/USD au même calendrier | 3,27 | 53,804 % |
| Appris sur ETH/BTC, après mélange de l’ordre dans la journée | 3,08 | 53,791 % |
| Appris sur ETH/BTC dans l’ordre réel | 3,08 | 53,849 % |
| CUT gelé, ces mêmes heures | — | 53,839 % |

L’apport nominal du dictionnaire ETH est **+0,011 point** face à CUT (IC95 % par mois **[−0,118 ; +0,175]**), **+0,046 point** face au dictionnaire BTC (**[−0,057 ; +0,151]**) et **+0,058 point** face à ETH mélangé (**[−0,057 ; +0,180]**). Aucun gain établi. Les six règles ETH et BTC ont quatre paires en commun, mais les différences n’améliorent pas clairement la décision (25 prévisions pivotent face à CUT). Le compte des mots doubles donne une mesure de compression descriptive, pas une preuve de qualité directionnelle. ETH/BTC partage le dénominateur BTC et ne remplace pas un test sur un marché non crypto. Il s’agit du transfert d’une famille de paires, pas d’une nouvelle règle de segmentation canonique au registre.

[Protocole préalable](PROTOCOL.md) · [Code](../../../research/token_grammar/borrowlex_h1_913.py) · [Métriques et empreintes](metrics.json). Deux répliques cohérentes. Données individuelles privées et réserve 2022–26 fermée.
