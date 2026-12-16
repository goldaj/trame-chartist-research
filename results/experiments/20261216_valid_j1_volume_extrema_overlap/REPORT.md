# VALID — Les deux candidats J+1 proches de 60 % ne s’additionnent pas sans les réponses

Rejeu à seuils natifs, identités vérifiées des dates, étiquettes, couvertures, probabilités de TWIN et seuils. Les deux candidats restent inchangés : ordre des extrêmes et coupe à mi-volume. Toutes les décisions comparées sont distinctes comme vecteurs sur chaque année.

| BA directionnelle | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | **55,698 %** |
| Extrêmes seuls | 60,260 % | 51,417 % |
| Mi-volume seul | 59,937 % | 53,877 % |
| Moyenne causale avec TWIN et les deux | 59,187 % | 52,313 % |
| Moyenne causale avec les deux témoins tournés | 56,198 % | 53,383 % |
| Oracle TWIN + extrêmes | 71,069 % | 60,297 % |
| Oracle TWIN + mi-volume | 70,121 % | 62,744 % |
| Oracle TWIN + les deux | 74,531 % | 65,712 % |
| Oracle TWIN + deux témoins tournés | 71,049 % | 64,402 % |

En 2020, **35** corrections de TWIN sont communes, **15** propres aux extrêmes et **11** propres au volume. En 2021, seulement **6** communes, **11** propres aux extrêmes et **20** propres au volume. Elles sont alors majoritairement des hausses, tandis que chacun des deux candidats dégrade surtout des non-hausses (24 et 23). Le choix rétrospectif des candidats réels dépasse le témoin de +3,483 points [0,202 ; 6,823] puis +1,310 [−1,654 ; 4,605]. Ce n'est pas ce que fait le vote : il ne bat pas le meilleur candidat de 2020 et perd 3,384 points contre TWIN en 2021. Pas de score confirmé ni de sélection supplémentaire sur 2020/2021.

Vérification locale en un fil, `python check.py pressure.py volume.py parent.py loader.py`. Les deux candidats et leurs dépendances sont verrouillés par empreinte. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée ; aucun résultat individuel de séance publié.
