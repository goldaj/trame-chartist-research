# VALID · Allonger le budget retire 13 certificats précoces

Parmi les **254 préfixes distincts** de longueurs 1 à 7, **179** certifient un premier facteur si l’on sait que le mot a huit lettres. Avec neuf lettres, **170** le certifient encore ; avec dix **169** ; avec onze ou douze **166**. Les mêmes 166 tiennent sur chacun des budgets testés 8 à 12. Il s’agit de préfixes uniques, pas du même dénominateur que les 256 mots complets du premier pilote.

Le préfixe `01110` certifie `0111` avec huit lettres. Avec neuf, `011101111` peut être tout entier le premier facteur : le certificat à huit dépend donc du budget. Dire « invariant à la suite » reste exact **à budget fixe**, pas quand la longueur admissible change. Le calcul lexical rapide reproduit la factorisation énumérée sur les 256 mots d'origine. Le témoin première lettre + temps restant est insuffisant pour certifier quel facteur : à mêmes longueur et première lettre, certains préfixes commençant par zéro sont certifiés, d'autres non (par exemple à longueur 7, `0001000` et `0000000`). Pas de preuve pour un horizon illimité.

Si le support vient d'une segmentation dynamique, le budget doit être connu à l'origine. Une échéance choisie avec la trajectoire observée ferait un autre protocole. Aucun marché, ajustement ni score. [Protocole](PROTOCOL.md) · [Code](fixture.cjs) · [Mesures](metrics.json).
