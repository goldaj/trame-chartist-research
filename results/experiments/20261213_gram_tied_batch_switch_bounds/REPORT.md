# GRAM · Certificat de ponctuation sous ordre partiel

[Protocole](PROTOCOL.md) · [Code reproductible](check.mjs), `node check.mjs`. Deux calculs sont comparés : énumération des 4 092 couples mot/signe précédent, et bornes par état (nombre de signes restants, dernier signe) sur 130 strates de longueurs 1–10. Dans chaque état, on ajoute 1 pour un prochain signe différent et prend les extrêmes sur les signes possibles. Les extrêmes concordent partout. Avec deux plus et deux moins après un plus, les deux mots `+-+-` et `++--` donnent respectivement 3 et 1 changements ; sur tous les ordres la borne est [1 ; 4]. Modifier le paquet suivant laisse la première décision inchangée dans la fixture.

| Seuil | Passage certain | Passage impossible | Indéterminé, prédécesseur connu | Indéterminé, prédécesseur inconnu |
|---:|---:|---:|---:|---:|
| 1 | 110 | 20 | 0 | 40 |
| 2 | 0 | 40 | 90 | 90 |
| 3 | 0 | 58 | 72 | 88 |
| 4 | 0 | 74 | 56 | 56 |
| 5 | 0 | 88 | 42 | 54 |
| 6 | 0 | 100 | 30 | 30 |

Strates équipondérées et sens du prédécesseur gardé dans le dénominateur même quand il est masqué pour la dernière colonne. Le témoin qui trie les plus avant les moins se trompe sur au moins un ordre réel dans chacune des strates indéterminées à prédécesseur connu. Un token peut donc conserver un certificat exact pour le premier changement, calculable seulement à la fermeture du paquet, mais il ne doit ni dater le changement à l'intérieur du paquet, ni inventer l'ordre du suivant. La certitude du premier changement disparaît dans des paquets unicolores si le signe qui les précède n'est pas connu.

Fixture seulement : ni fréquence de marché, ni log de réception, ni prévision, ni accès à la réserve.