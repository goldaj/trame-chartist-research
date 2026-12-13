# H1 · Le double cycle net n’a pas le support nécessaire

Sur **8 760 heures de 2021**, 8 758 ont les sept bougies M1 clôturées requises. Le double cycle net ne ferme que **13 fois (0,15 %)** et couvre **7 erreurs CUT**. Choisir parfaitement sur ces seules heures ferait passer CUT de **53,807 %** à **53,887 %** sur ce lot, très loin des 60 % demandés. C’est un plafond rétrospectif, pas un score.

| Témoin | Émissions | Erreurs CUT accessibles, baisse/non-hausse puis hausse | Plafond |
|---|---:|---:|---:|
| Premier cycle net ordinaire | 3 546 | 810 / 813 | 72,338 % |
| Résistance au retrait d’un arc net | 13 | 2 / 5 | 53,887 % |
| Première direction brute gardée par paire, sans annulation | 13 | 2 / 5 | 53,887 % |
| Résistance nette après permutation | 12 | 3 / 3 | 53,876 % |

Les 13 origines certifiées sont exactement les mêmes dans les deux bras robustes, donc l’annulation de transition ne fournit **aucun support distinct dans ce lot**. Le cycle ordinaire peut toucher beaucoup d’erreurs, mais cela ne montre pas qu’il sait lesquelles corriger. Aucune variante ajustée ni seuil relancé : on écarte le routeur limité au certificat robuste sur le lot 2021.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). Deux exécutions identiques, `OPENBLAS_NUM_THREADS=1 python run.py <M1-2021> <CUT>`. Deux fenêtres incomplètes conservées au repère. Réserve fermée ; le résultat est distinct du CUT global 2017–21.
