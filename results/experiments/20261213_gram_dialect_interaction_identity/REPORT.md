# GRAM — concaténer deux dialectes ne donne pas un sélecteur au modèle linéaire

[Protocole avant calcul](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json) · [Test J+1 apparié](../20261213_d1_dialect_common_closures/REPORT.md)

**Identité composante par composante.** Pour deux émissions A et B et un mode r prenant ±1, l'émission choisie est **(A+B)/2 + r×(A−B)/2**. La première partie n’a pas besoin du routeur ; la seconde est une interaction. Un modèle à entrées simplement concaténées A, B et r ne peut pas fabriquer cette interaction en restant affine.

Fixture des 18 cas, dont 12 non à égalité, cible « la lecture choisie est supérieure à l'autre » :

| Régression affine régularisée | Exactitude sur la fixture |
|---|---:|
| Mode et deux lectures concaténés | 50,00 % |
| Lecture choisie seule | 83,33 % |
| Lectures choisie et écartée, dans cet ordre | 100 % |
| Concaténation et contraste orienté | 100 % |

Le dernier témoin n'ajoute **aucune observation** : il rend la même relation accessible au décodeur. Sur marché, comparer à budget égal et avec une pénalité cohérente, car le changement de coordonnées peut lui-même modifier la régularisation. Le mauvais score historique du témoin à deux lectures ne prouve donc pas que choisir une frontière livre de l'information nouvelle. Pour éviter l'illusion inverse, le contraste n'a de sens que si les deux émissions sont disponibles à t. Deux replays exacts de la fixture ; aucun score BTC ni réserve.