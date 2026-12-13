# GRAM · Certifier le signe sans modifier les marges

Une table de correspondance `(a,b;c,d)` a un déterminant (D=ad-bc) et une taille (n=a+b+c+d). Échanger deux affectations en gardant exactement les deux marges déplace les comptes de `(+1,−1,−1,+1)` ou l'inverse. En développant le produit, les termes quadratiques s’annulent : **le déterminant change de ±n**. Si (D>0), les deux diagonaux (a,d) sont strictement positifs, donc le déplacement vers le signe opposé est faisable ; si (D<0), c’est pareil pour (b,c). Le signe est strictement robuste sous un tel échange **si et seulement si `|D|>n`**. Ce n'est pas la garde DECOUPLE, qui teste des majorités lors d'un ajout d'une observation.

Le test le vérifie sur **58 905 tables** de taille 0 à 32 : 35 476 certifiées, 7 904 inversions strictes après un ajout, aucune entre signes certifiés opposés en ≤2 ajouts. C’est aussi une borne générale : partir avec `|D|>n` et finir dans l’autre signe avec `|D'|>n+k` nécessite un écart > (2n+k). Un ajout change le déterminant d’au plus (n), deux d’au plus (2n+1).

Dans cette plage, premier exemple à quatre ajouts à une cellule : `(0,4;6,13)` avec `D=-24,n=23`, puis `(4,4;6,13)` avec `D=28,n=27`. À trois ajouts, absence dans le domaine testé seulement : hors domaine, `(0,10;10,70)` puis `(3,10;10,70)` donne −100→+110, sur tailles 90→93, donc c’est possible. Un parseur peut mémoriser le dernier signe certifié et fermer au premier signe certifié opposé, en exposant aussi l’état non certifié. Pour un transfert, comparer au même masque, à la durée seule et aux marges, et vérifier la couverture avant tout entraînement.

[Protocole](PROTOCOL.md) · [Code](fixture.py). Deux sorties identiques. Aucun fit, score BTC ou réserve.
