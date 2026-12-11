# GRAM · Deux horloges lexicographiques qui ne peuvent pas glisser

Projeter les quatre lettres de signe et amplitude en deux mots binaires. Sur chaque préfixe 4–8, lire la longueur du premier facteur de la factorisation de Lyndon sur chaque mot, et appeler la frontière propre si cette longueur est strictement inférieure à celle du préfixe. L'hypothèse originale cherchait, après accord propre, la première divergence en conservant deux frontières propres à toutes les étapes intermédiaires. **Aucune fermeture sur 65 536 mots** ; même impossibilité en complémentant l'alphabet d'amplitude.

## Pourquoi

Dans la boucle de la première factorisation, si la lecture a déjà rencontré une comparaison stricte qui l'arrête, ajouter une lettre ne change rien au premier facteur. Sinon l'index j atteint la fin n, le décalage k définit p=n−k. Une lettre plus petite arrête la boucle et laisse p inchangé ; l'égalité incrémente ensemble j et k et laisse également p inchangé ; une lettre plus grande remet k à zéro et fait du dernier préfixe entier le premier facteur. Une première frontière propre ne peut donc pas se déplacer en restant propre en une extension. Par induction la règle principale n'a aucune fermeture, indépendamment de l'alphabet.

## Variante observable, distincte

Fermer si, après accord propre, **une seule** horloge perd sa frontière propre. 5 860 fermetures (8,94 % des mots), aux longueurs 5/6/7/8 : 2 944 / 1 312 / 1 080 / 524. Exemple 00000002, en ajoutant 2, les longueurs 1/1 deviennent 8/1. Pour le futur rejeu, comparer mêmes origines et mêmes masques, durée, identité de l'horloge perdue, ancienne longueur, première perte sans exiger d'accord, une autre lecture de la lettre courante et ordre binaire inversé. Le premier mécanisme (deux frontières conservées) est réfuté et ne doit pas être inscrit comme règle testée sur le marché. Aucun fit BTC.

[Code](../../../research/trame_parallel/gram_lyndon_clock_desync.py) · [Métriques](metrics.json). Deux exécutions identiques.
