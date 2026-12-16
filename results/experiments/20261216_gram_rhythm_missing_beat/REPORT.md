# GRAM — Un battement manquant peut changer le token sans changer le déplacement final
Sur **98 304 omissions synthétiques** (16 384 phrases, six positions masquées), traiter la phrase observable comme complète ne retrouve que **41,97 %** des codes vrais. Le défaut ne s'annule pas parce que la durée totale reste la même.

Si le parseur sait que **exactement un** battement manque et connaît l'alphabet des durées, il peut parfois certifier le code sans savoir où le battement a disparu : **49,38 %** de couverture entière, avec zéro erreur parmi les certificats, par construction exhaustive. Les trois champs peuvent être conservés séparément dans **74,08 % / 71,52 % / 72,32 %** des cas. Connaître la position de la fusion élève la couverture entière à **67,27 %**, toujours sans deviner le partage.

Le certificat dépend d'une hypothèse forte : exactement une omission et un alphabet discret connu. Sur le marché, si cette hypothèse n'est pas attestée, un blanc d'archive n'est pas un « silence rythmique ». Conserver des champs inconnus ou reprendre après une fenêtre complète plutôt que fabriquer un rythme. Aucun score de BTC, aucune réserve lue.

[Protocole avant calcul](PROTOCOL.md) · [Code](check.js) · [Comptes exacts](results.json).
