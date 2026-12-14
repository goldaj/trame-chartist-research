# GRAM : tokens certifiables malgré un trou dans le flux

Fixture exhaustive de sept signes ±1, un bloc contigu de longueur un ou deux effacé. La réception sait quels indices manquent, mais pas leur contenu ; les autres arrivent à l’indice courant. Même grammaire dynamique que la fixture de réception : seuil 2 après token initial ou non négatif, seuil 3 après token négatif ; durée maximale 3 ; un token expose début, fin et signe. Ne pas clôturer un segment inachevé.

À chaque indice, énumérer les complétions possibles du seul préfixe vu. N’émettre que le plus long préfixe de tokens identique dans toutes les complétions. Comparer à l’attente derrière le premier trou, et à une imputation +1. Vérifier absence de révisions et identité de chaque émission avec la référence sans trous ; compter nouveaux tokens certifiés et faux tokens imputés. Distinguer dénominateurs par type de trou, pas de test marché ni de score H+1/J+1. Une vraie source doit explicitement signaler les indices absents.
