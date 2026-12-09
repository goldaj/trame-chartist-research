# D1-784 · PREFIXWITNESS

La coupe attend que plusieurs sous-chaînes compatibles se réduisent à **un seul témoin** dans l’heure précédente. La minute ferme **1 781 jours sur 1 826 (97,5 %)** : en moyenne après 60,5 minutes sur une fenêtre de six heures, contre 96,0 minutes en M5. Elle ne prédit pas mieux pour autant : **53,842 %** à J+1, contre **54,521 % pour TWIN**, soit **−0,678 point** (IC 95 % par blocs mois [−1,952 ; +0,595], 97 choix changés).

| Même MONITOR | Coupes | Direction, TRAIN court | Direction, TRAIN long |
|---|---:|---:|---:|
| Un seul témoin, M1 | 1 781 | 53,775 % | 53,842 % |
| Un seul témoin, M5 | 1 638 | 53,512 % | 54,004 % |
| Dictionnaire M1 lu à l’envers | 1 784 | 54,368 % | 54,470 % |
| Une correspondance M1 suffit | 1 826 | 51,623 % | 51,716 % |

Le TRAIN plus long apporte 619 certificats M1 supplémentaires (1 240 contre 621), mais +0,067 point seulement (IC [−1,266 ; +1,370]). Le témoin à l’envers décrit autre chose et obtient un meilleur point estimé : le test n’établit pas l’avantage prédictif d’une bonne syntaxe sur ce découpage. Le Brier nominal 0,247607 contre 0,247736 ne change pas cette conclusion sur la direction.

[Protocole](PROTOCOL.md) prépublié `33694790937ea6357ee96b99c0fe2ccc56404a1e` ; sa fixture abrège la fin du dictionnaire avec des lettres sans effet, que l’outil explicite pour garantir qu’il reste quatre places à chaque départ. [Code et fixture](../../../research/token_grammar/prefixwitness_d1_784.py), [agrégats et empreintes](metrics.json). Deux répliques identiques des agrégats (`78988d8f822c21530a398b4d059628628822bb6801b38eade3effec28eaf37bb`) et des prédictions privées (`820e494b2c580372190281fcfe1e49d298ec5b68bc5ec3f9e6d10aa0a4cd57d7`). Depuis la racine du dépôt avec les entrées épinglées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.prefixwitness_d1_784 SORTIE`. Pas d’ordre, de prix brut ni de prédiction individuelle publiés ; réserve 2022–26 fermée.
