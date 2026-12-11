# GRAM · La première synchronisation impose bien le dictionnaire 0

Le graphe est fini : départ dans les quatre états, appliquer chaque lettre à tous les candidats. Si l’on **s’arrête au premier singleton**, six ensembles non singletons sont accessibles (masques 15, 9, 7, 6, 5, 3) et le seul singleton est l’état 0. Donc initialiser à 0 à la frontière *déjà localisée* est exactement équivalent, quel que soit le flux. Ne remplace pas par une frontière arbitraire.

Sans s’arrêter à la première synchronisation, les quatre états sont accessibles : exemples 00, 001, 0011, 00110. La conjecture plus forte est donc fausse. Un bit de parité retenu en mémoire ne se synchronise jamais à partir d’une parité inconnue ; un automate jouet accepte deux premiers états de reset. L’alias H1-1318 est démontré pour sa convention, pas déduit d’une seule cohorte. Aucun ajustement ni accès à la réserve.

[Protocole avant test](PROTOCOL.md) · `node prefix_reset_powerset.js`. Deux sorties identiques. La distinction premier singleton/singleton ultérieur a été vérifiée séparément après la réfutation de l’hypothèse forte.