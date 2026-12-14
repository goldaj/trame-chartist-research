# GRAM : inversion entre deux dictionnaires à alphabet inchangé

**589 824 contrôles de préfixes** sur 65 536 flux, aucune modification de coupe déjà émise ; échange des deux dictionnaires ne change pas les frontières. 17 172 flux émettent une coupe. Les deux exemples `caaaaaaa` et `aaaaaaac` ont même longueur, même histogramme et mêmes coûts totaux par code (10 / 22 bits), mais pas la même coupure. La frontière utilise donc le chemin d’avantage relatif, et non le meilleur coût final. Les codes ont été vérifiés préfixes et satisfont l’égalité de Kraft.

La fréquence de coupe est propre à l’alphabet synthétique. Un témoin qui reçoit le même chemin instantané des différences de coût peut en déterminer les coupes, donc un pilote devra aussi tenir cette information constante et comparer le regroupement, non le simple accès au chemin. Aucun ajustement ni résultat de marché. [Protocole](PROTOCOL.md) · [Code](check.js) (`node check.js`).
