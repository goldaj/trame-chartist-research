# GRAM · Quel flux garde-t-on après annulation ?

FIFO et LIFO donnent exactement le même solde signé, mais pas les mêmes âges : **2 592 des 5 454** mots de solde non nul présentent un écart, jusqu’à **6 pas** de moyenne. FIFO conserve les |solde| derniers éléments du signe résiduel après le dernier zéro ; son inventaire ne peut pas être plus ancien que celui de LIFO, même en comparant chaque rang. Après ce zéro, le signe ne change pas sans repasser par zéro ; chaque arrivée du même signe ajoute un élément en fin de file, chaque arrivée inverse en retire le premier. Le miroir et tous les préfixes ont été contrôlés.

Même en tenant fixes l’histogramme, le dernier zéro et l’âge du dernier élément du signe, il reste plusieurs écarts possibles dans **142 des 562** classes. Par exemple, la seule arrivée positive se produit au pas 7 ou au pas 6 d’un mot de huit pas (sept négatifs). L’écart d’âge est alors respectivement 5/6 et 2/3 de pas. Cela qualifie une information d’ordre supplémentaire, pas un score de prévision. Il s’agit d’une convention d’encodage, pas d’une affirmation sur l’identité des ordres en carnet. L’âge en pas n'est pas le temps de réception.

`python run.py` · [Protocole](PROTOCOL.md) · [Métriques et exemple](metrics.json).
