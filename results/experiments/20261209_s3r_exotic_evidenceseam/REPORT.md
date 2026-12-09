# H1-929 · EVIDENCESEAM
Les deux lectures apprises avant 2015 traitent la bougie soit comme deux voies indépendantes, soit en permettant à la mèche et au corps précédents de s’informer mutuellement. Un token ferme quand deux bits de preuve s’accumulent successivement en faveur de chaque explication. Les paramètres des deux lectures ne changent pas en cours de préfixe. [Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/evidenceseam_h1_929.py) · [Agrégats](metrics.json).

- La lecture croisée donne **3,416 bits** par paire de symboles à prédire, contre **3,654** en voies séparées, sur les mêmes transitions internes M1. En M5, 2,610 contre 2,704 bits. Ce gain de codage ne concerne pas la direction.
- La règle de bascule produit **661 fermetures M1** (médiane 24 min), **55,724 %** à H+1 contre **55,714 % CUT**, soit +0,010 point (IC mois [−0,009 ; +0,028]). Elle ne change que **12 décisions**. La première certification seule donne 55,696 % ; la bascule marque contre unigramme 55,709 %. Aucun gain établi sur la direction.
- Aucune fermeture M5 ne donne lieu à un ajustement ; ce n’est pas un score égal à CUT obtenu par un modèle.

17 520 fenêtres pour apprendre la syntaxe sans labels (2013–14), 17 524 pour entraîner la correction directionnelle (2015–16, 195 fermetures M1). Aucun réajustement en évaluation et aucune utilisation de 2022–26. Deux replays CPU octet pour octet ; données et prévisions par origine privées.
