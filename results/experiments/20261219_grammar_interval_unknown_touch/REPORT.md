# Premier passage : renvoyer les possibilités plutôt que deviner l'ordre

Sur les **7 776** suites synthétiques de cinq cellules, le calcul incrémental retrouve exactement le résultat de l'énumération des complétions. Il obtient **3 904 résultats uniques** et **3 872 cas ambigus**. La règle qui ignore les trous et préfère la hausse en cas de double touche donne un signe possible mais pas nécessaire dans ces 3 872 cas. Ce n'est pas un taux d'erreur réel : l'alphabet est énuméré uniformément à des fins de test, sans calibrage sur le marché.

- Sans trou, il reste **1 031 ambiguïtés sur 3 125** suites, dues à une double touche d'ordre inconnu. Une série complète n'établit donc pas l'ordre intrabougie.
- Dans **13 632 vérifications** d'effacement d'une cellule après un premier contact univoque, le signe ne change jamais. Un trou tardif ne bloque pas la sortie déjà acquise.

**Décision :** garder l'ensemble admissible parmi haut/bas/aucun tant que la première touche est ambiguë. Un identifiant de cellule manquante n'est pas équivalent à zéro échange attesté. Ce test suppose qu'une cellule inconnue peut porter n'importe quelle première touche ; une enveloppe agrégée certifiée pourrait resserrer l'ensemble, mais elle n'est pas supposée ici. Deux rejeux identiques. [Protocole](PROTOCOL.md) · [Code V8](check.js) · [Agrégats](aggregate.json). Aucun score BTC ni prix de réserve.
