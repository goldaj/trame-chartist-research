# Retour miroir : le même mouvement net ne ferme pas toujours au même endroit

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). Énumération des 6 561 mots de longueur 8. Le premier suffixe signé miroir ferme immédiatement le segment, **sans redécoupage du passé ni perte du segment ouvert**. Les trois parseurs passent les tests de préfixe et de symétrie du signe sur tous les mots et chaque coupure. L'histogramme est calculé seulement comme contrôle de la fixture.

- Le miroir ferme 0/1/2 segments sur **4 521 / 2 004 / 36** mots. Le retour simple en ferme sur **4 207 / 2 290 / 64** et la fenêtre fixe toujours deux.
- Les frontières du miroir et du retour simple diffèrent dans **526/6 561** cas (8,0 %) ; celles du miroir et de la fenêtre fixe ne coïncident que 36 fois.
- Sur 45 histogrammes, 24 (regroupant 5 922 mots) contiennent plusieurs signatures de frontières au miroir. Exemple à quatre éléments : `+ − − +` ne ferme pas au miroir et `+ − + −` ferme, mais les deux ferment au retour simple.

L'effet est structurel, pas prédictif : **68,9 %** des mots de huit symboles restent sans token miroir fermé en fin de fenêtre. Pour un essai marché, conserver et coder l'état ouvert, mesurer la couverture sur l'intégralité des dates et comparer à un témoin causal apparié en durée, pas à deux clôtures par fenêtre. Pas de score, réserve ou changement du décompte canonique. Rejeu `python check.py`, fractions absentes, tests exhaustifs.