# H1 : une compression locale préserve le flux, pas le comptage naïf

[Protocole](PROTOCOL.md) · [Code](check.py). Rejeu : `python check.py BTCUSDT-trades-2021-11-01.zip`. Empreinte officielle et ordre des IDs vérifiés, fixture avec côtés opposés dans la même milliseconde.

**1 472 636 exécutions → 1 209 004 groupes** (17,90 % de lignes en moins), volumes entiers par côté et nombres bruts préservés sur **1 440 minutes** si la multiplicité est gardée. Sans multiplicité, le compteur diffère sur les 1 440 minutes. Le témoin minute × côté ne demande que **2 880** lignes et conserve les mêmes sommes et comptes, mais perd toutes les transitions à l'intérieur d'une minute. C'est un ratio de lignes, pas une mesure d’octets ou de téléchargement.

Utiliser le témoin minute × côté comme témoin d'information, pas comme équivalent d'une grammaire à ordre subminute. Le petit gain du regroupement local ne démontre ni l'économie du fichier officiel aggTrades, ni l'équivalence de son ordre ; il faut qualifier cette source séparément pour une fenêtre continue. Pas de preuve de réception, de score directionnel, ni d'accès à la réserve.