# GRAM · Certifier une compensation plutôt que croire le total arrondi

Deux mots ont le même net **+12**, mais l’un ne compense rien et l’autre reste à **au moins 54,55 %** de compensation malgré l’arrondi. À l’inverse **[9, −4, 2]** paraît compenser **53,33 %**, mais peut descendre à **37,50 %** : il ne ferme pas avec le seuil robuste à 50 %.

| Variations synthétiques | Net affiché | Compensation au point affiché | Bornes tenant compte de l’arrondi |
|---|---:|---:|---:|
| +4, +4, +4 | +12 | 0 % | 0–0 % |
| +20, −10, +2 | +12 | 62,50 % | 54,55–70,97 % |
| +9, −4, +2 | +7 | 53,33 % | 37,50–71,43 % |

Pour des composantes dont le signe ne varie pas dans la boîte d’arrondi, la somme des absolus est une fonction affine positive. Le minimum de la compensation est l’un des sommets de la boîte : c’est le minimum de deux quotients affines, qui sont chacun bornés par leurs valeurs aux sommets. Pour le maximum, si la boîte permet un net nul, la compensation vaut 100 % à ce point ; sinon le maximum est aussi à un sommet. La quatrième fixture teste précisément le net nul intérieur. La fermeture est causale au premier vecteur déjà arrivé qui certifie la borne basse, pas le premier qui dépasse 50 % à l’arrondi.

Aucune hypothèse de mesure indépendante dans le monde réel : la boîte indépendante est le cas de test. Une contrainte de total officiel pourrait la resserrer, sans écraser un total officiellement arrondi. Ce mécanisme documente une composition comme les flux TIC, pas un score de prévision. [Protocole](PROTOCOL.md) · [Code](replay.mjs) · [Agrégats](metrics.json).
