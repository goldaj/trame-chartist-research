# H1-896 · WINDINGCANCEL

**Une boucle orientée peut s’annuler, sans améliorer la direction BTC.** Les trois classes du corps sur l’amplitude forment un anneau. On compare le premier retour à la classe de départ après un tour net, puis sa compensation par un parcours dans le sens opposé. Une pause sans volume ou amplitude met fin à l’épisode inachevé et réinitialise l’ancre, sans déplacer une fermeture déjà émise.

| Variante | Fermetures 2017–21 | Âge médian | TRAIN 2015–16 | TRAIN 2013–16 |
|---|---:|---:|---:|---:|
| M1, tour compensé | 16 139 | 29 min | 55,600 % | 55,666 % |
| M5, tour compensé | 2 419 | 50 min | 55,714 % | 55,710 % |
| M1, premier tour net sans compensation | 38 542 | 14 min | 55,655 % | 55,680 % |
| M1, retour après visite des trois classes | 40 604 | 9 min | 55,599 % | 55,696 % |
| CUT gelé | repli, 43 800 origines | — | 55,714 % | 55,714 % |

M1 long change 279 décisions, delta −0,049 point (IC95 % par mois [−0,117 ; +0,019]), Brier 0,245649 contre 0,245642. Sur 918 fermetures communes, M1 long 56,316 %, M5 long 56,758 %, CUT 57,093 %. Le sommet de parcours stocké dans les diagnostics est mesuré dans l’unité pondérée par le pas de l’horloge, à diviser par 5 si l’on veut le nombre de pas pour M5. Le signal topologique n’est pas une preuve de mouvement du prix. L’historique long augmente le nombre de fermetures M1 en apprentissage de 530 à 1 356, sans supériorité établie.

[Protocole avant exécution](PROTOCOL.md) · [Code](../../../research/token_grammar/windingcancel_h1_896.py) · [Métriques et empreintes](metrics.json). Deux répliques identiques ; tests de boucle, de pause et de suffixe. Données individuelles privées, réserve 2022–26 fermée. Depuis la racine :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/windingcancel_h1_896.py /tmp/trame-windingcancel
```
