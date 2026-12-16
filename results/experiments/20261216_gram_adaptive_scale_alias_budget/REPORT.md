# GRAM — Conserver la version du seuil ne restitue pas la classe absolue

Sur 6 561 chemins d’amplitude, un bit relatif dit qu’un mouvement atteint son seuil d’époque. On cherche la classe absolue ≥2, pas la direction du futur.

| Encodage | Cellules occupées | Classe absolue certaine |
|---|---:|---:|
| Bit relatif | 2 | 0,00 % |
| Relatif + version du seuil | 3 | 19,44 % |
| Relatif + classe absolue | 4 | 100,00 % |
| Classe absolue seule | 2 | 100,00 % |

Exemple : au seuil relatif de 3, 1 et 2 sont tous deux sous le seuil alors que leur classe absolue diverge. Le numéro de seuil évite de confondre les référentiels, mais ne rend pas la quantification inversible. À budget égal, un bit absolu protège explicitement la quantité cible ; la variante statique dit même toute cette classe avec un bit, mais elle ne conserve pas le test relatif. Le compromis dépend donc de ce que le décodeur doit récupérer.

Si on remplace rétroactivement tous les seuils par le dernier, **31,75 %** des symboles avant le dernier pas changent ; **92,49 %** des chemins subissent au moins une réécriture. La version chronologique passe le test d’extension sans changer le préfixe. Si TRAME renormalise après chaque bougie, ne pas réencoder la séquence des anciennes prévisions ; distinguer symbole d’époque et reconstruction actuelle. Ces proportions ne sont pas des taux observés sur BTC.

[Protocole](PROTOCOL.md) · [Calcul](check.mjs) · [Agrégats](metrics.json).
