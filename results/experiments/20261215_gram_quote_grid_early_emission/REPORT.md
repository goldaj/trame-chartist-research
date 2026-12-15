# GRAM · Certifier le côté élargit la couverture, pas l'avance

| Sur 729 chemins synthétiques | Seuil 2/3 | Seuil 4/3 |
|---|---:|---:|
| Franchissements sur valeurs centrales | 726 | 422 |
| Côté déjà certain au cours du préfixe | 242 | 422 |
| Côté et date certains | 162 | 242 |
| Côté certain plus tôt que la date, si les deux finissent certifiés | 0 | 0 |
| Aucun franchissement central mais franchissement possible | 3 | 304 |

Au seuil 2/3, la lecture centrale annonce 484 franchissements dont le côté ne peut jamais être certifié sur les six pas. En acceptant une émission “côté sûr, date inconnue”, on augmente la couverture de 162 à 242 chemins, **sans l'émettre plus tôt** dans les cas où la date finit par être connue. Au seuil 4/3, le côté central annoncé est toujours certain, mais on manquerait 304 possibilités en interprétant “aucun franchissement central” comme “absence certifiée”.

Exemple [0,1,1,1,1,2], au seuil 2/3 : la lecture centrale émet au pas 2, le côté n'est certain qu'au pas 6. Énoncé sur des niveaux compatibles avec un arrondi fictif à unité entière; pas une règle d'exécution ou un score de prévision. [Protocole](PROTOCOL.md) fixé à `91fe13e55e2ffedbe8f26213d007fedf5d9846e4`, [mesures](metrics.json), [code](check.py), rejeu `python check.py`. Permanence des émissions vérifiée, réserve fermée.