# GRAM · Additionner deux gestes peut inventer une clôture miroir

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). 65 536 mots synthétiques, coupes alignées aux gestes 4 et 8. On n’utilise aucun prix ou label.

| Front testé séparément | Miroir fin exact | Somme des paires seule | Somme + écart absolu | Somme + écart signé |
|---|---:|---:|---:|---:|
| 4 gestes | 4 096 | 9 216 | 7 168 | 4 096 |
| 8 gestes | 256 | 1 296 | 784 | 256 |

La somme seule produit **5 852 mots sans aucune clôture fine** et avance le premier front de 8 à 4 chez 20 mots qui ferment vraiment. Ajouter l’écart absolu réduit ces nombres à 3 516 et 12, sans supprimer les faux miroirs. Exemple à quatre gestes `[-2,-1,+2,+1]` : les sommes sont opposées, les écarts absolus identiques, mais la fin exacte attendue est `[+1,+2]`.

Avec le signe de l’écart, disparition de toutes les collisions : de `s=a+b` et `d=b-a` on retrouve `a=(s-d)/2`, `b=(s+d)/2` ; sous miroir opposé, `s` change de signe et `d` se conserve. Ce dernier contrôle **reconstruit deux gestes**, il ne compresse donc pas magiquement l’information. Pour un token multi-échelle on peut soit conserver cet ordre, soit nommer la clôture grossière une autre règle et mesurer son propre signal. Ne jamais présenter l’accord après agrégation comme preuve d’un accord fin. Rejeu : `python check.py`.
