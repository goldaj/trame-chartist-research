# GRAM — Un décalage opposé peut casser l’appariement sans renommer les colonnes

Sur **1 024 couples** de deux voix artificielles, une rupture de la première voix sélectionne le signe suivant de la deuxième. Lire le signe précédent plutôt que suivant change **496 signatures**. Sur les **504 groupes** de mêmes marges et même valeur témoin, **148** (480 couples) ont plusieurs signatures réelles possibles. Le vrai champ n'est donc pas une transformation affine des marges et du témoin : il n'est pas même une fonction de ces champs.

Exemple : première voix `+----`. Les secondes voix `-+---` et `--+--` gardent le même nombre de plus et de changements. Le témoin lit `−` dans les deux cas, le bras réel lit `−` puis `+`. Toutes les lettres sont dans une fenêtre déjà fermée ; « suivant » ne vise pas le futur à l'origine de prévision.

Ce contrôle serait utile avant de tester un résidu triangulaire et un prix dans la même fenêtre. Il ne garantit pas que les deux bras auront la même distribution ni que l'une des deux voix apportera un signal. Sur les séries réelles, contrôler aussi le masque, l’âge et la fréquence des ruptures ; la fixture n’est pas un backtest.

[Protocole](PROTOCOL.md) · `python run.py` reproduit le test exhaustif.