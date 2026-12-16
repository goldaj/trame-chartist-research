# GRAM — Une part qui baisse ne signifie pas que les positions diminuent
Exemple : une position nette de **4 sur 10** devient **5 sur 15**. La position augmente, mais sa part passe de 40 % à 33,33 %. Un token qui n’encode que « part en baisse » perd cette distinction.

Sur **193 600** transitions synthétiques (numérateur net signé et dénominateur de 1 à 20) :

- Sur **10,65 %** des transitions, les signes des deux variations diffèrent ; sur **7,21 %**, ils sont opposés et tous deux non nuls.
- Avec le seul signe du ratio, **aucune des trois étiquettes** ne suffit à identifier le signe du numérateur sur toutes les transitions compatibles. Ajouter le sens de variation du dénominateur permet d’identifier la direction du numérateur pour seulement **6,37 %** des cas de ce banc.
- Dans **1 340** transitions, le ratio est inchangé alors que le numérateur change. Réutiliser le dénominateur précédent permet bien de retrouver le sens du numérateur, mais **ce n’est plus la variation de la part réelle**.

La représentation utile sépare direction du net, direction de la part, changement d’encours, et millésime de chacun. Elle préserve l’information sans prétendre qu’elle améliore la prédiction. L’exhaustion synthétique pondère ses cas uniformément ; ses pourcentages ne mesurent pas la fréquence de marché. Rejeu `node check.mjs`. [Protocole](PROTOCOL.md) · [Code](check.mjs) · [Agrégats](metrics.json).
