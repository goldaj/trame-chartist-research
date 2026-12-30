# Syntaxe LZ78 J+1 : récurrence de phrases et contrôle d'ordre

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). 366/366 BA parent identiques; 54 nouvelles évaluations, 420 scores/rejeux. 256 mots synthétiques, complément invariant et deux découpages connus, 756 préfixes de routeur; deux replays exacts 21,002 et 21,266 s. CAL seul choisit la direction, sous support ≥5 par classe, repli LAST ; aucun réglage après MONITOR. Dans le mot de 16 signes, le nombre de phrases LZ78 peut différer après inversion temporelle tout en conservant le contenu (181/731 dates récentes). Ce n'est pas une mesure d'entropie asymptotique.

| Bras | 2015 | 2016 | 2017 | 2018 | 2019 | 2020–21 | 2020–21 borne LAST |
|---|---:|---:|---:|---:|---:|---:|---:|
| LZ16 | 56.690% | 50.531% | 47.409% | 44.100% | 51.288% | 51.107% | -8.973 pts |
| LZ-COUNT16 | 54.593% | 47.143% | 55.689% | 49.513% | 46.718% | 50.801% | -10.907 pts |
| LZ-JOINT | 53.566% | 47.390% | 57.412% | 50.694% | 49.310% | 52.449% | -8.640 pts |
| LZ-REV | 48.341% | 52.665% | 47.643% | 46.414% | 50.440% | 44.710% | -17.787 pts |
| LZ-LAG7 | 50.645% | 55.348% | 47.839% | 43.684% | 52.883% | 49.135% | -11.978 pts |
| LZ-SHIFT | 42.761% | 52.408% | 48.230% | 44.511% | 49.113% | 44.486% | -18.517 pts |
| LZ-JOINT-REV | 53.833% | 49.551% | 57.580% | 52.206% | 45.055% | 51.337% | -9.519 pts |
| LZ-JOINT-LAG7 | 53.167% | 53.059% | 49.914% | 53.903% | 49.708% | 51.555% | -9.517 pts |
| LZ-JOINT-SHIFT | 51.555% | 48.095% | 50.732% | 52.290% | 50.371% | 49.465% | -12.065 pts |


En 2017, LZ-JOINT atteint 57,412 %, borne delta +1,003 LAST/+1,951 COUNT, mais −3,773 contre le contrôle ordre inversé. Celui-ci atteint 57,580 % et seules ces deux variantes ont les deux bornes positives. LZ16 en 2015 atteint 56,690 % (+4,378 LAST mais −3,219 COUNT). En 2020–21 LZ16 51,107 % (151R168D, borne −8,973 LAST), 723/731 origines couvertes, LZ-JOINT 52,449 % (135R154D, b−8,640 LAST/−4,202 COUNT, 501/731 couvertes). LZ16 dépasse ses témoins inversés/shift sur le lot récent mais perd contre les références simples ; aucune amélioration transportable. 12/54 bornes positives LAST, 2/54 LAST+COUNT mais une est le témoin inversé et aucune ne démontre l'ordre utile ; 0/54 ≥60%. Aucun gain confirmé. Ne pas ajuster longueur ou lissage sur ces fenêtres. Réserve fermée.
