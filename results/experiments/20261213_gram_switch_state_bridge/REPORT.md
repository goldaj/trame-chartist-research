# GRAM · Les bornes locales ne s'additionnent pas toujours exactement

[Protocole avant analyse](PROTOCOL.md) · [code](check.mjs) : `node check.mjs`. Trois paquets de trois événements, 64 suites de comptes et deux signes initiaux. À longueur et histogrammes identiques, garder les extrêmes conditionnels au signe terminal retrouve toujours les extrêmes par énumération. La somme naïve des extrema de chaque paquet perd la dépendance au signe précédent.

| Préfixe | Bornes plus serrées avec état | Seuils décidés en plus |
|---|---:|---:|
| 1 paquet | 0/128 | 0/384 |
| 2 paquets | 40/128 | 48/768 |
| 3 paquets | 70/128 | 96/1 152 |

Exemple : prédécesseur moins, nombres de plus `[0,1,0]`. Il y a toujours exactement deux changements après trois paquets, alors que la somme des bornes locales donne [1,3]. Aucun des préfixes ne change quand on le prolonge. Un parseur peut donc émettre un seuil certain à la fermeture du paquet, sans antidater la frontière ou trancher entre chemins compatibles. Le seuil ici porte sur un cumul depuis une origine fixe, sans remise à zéro ; un découpage récursif à remises à zéro volontaires demanderait un test distinct.

Fixture seule et strates équipondérées : pas de fréquence de marché, pas de performance BTC ni de réserve.