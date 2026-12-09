# H1-774 · ERASEJOINT

Masquer successivement chaque lettre d'une fenêtre passée, sans recoller les voisines, départage les répétitions fragiles des motifs redondants. Le produit corps×mèches aux mêmes moments cherche une fragilité commune qui n'est pas résumée par les fréquences seules. Score sur les 43 800 origines, dont 43 056 avec correction apprise.

| Variante | Exactitude équilibrée | Corrections / dégradations vs CUT |
|---|---:|---:|
| CUT | 55,714 % | 0 / 0 |
| Fréquences de bigrammes | 55,678 % | 175 / 191 |
| Fragilités séparées | 55,566 % | 686 / 751 |
| Fragilités jointes | 55,456 % | 704 / 816 |
| Interaction déphasée de 5 cases | 55,498 % | 707 / 801 |

L'interaction change 394 décisions face au témoin déphasé et les champs d'interaction diffèrent sur 68,35 % des fenêtres ajustées. Elle ne bat aucun témoin. Écart joint–CUT −0,258 point (IC apparié mensuel 95 % [−0,442 ; −0,089], borne corrigée −0,468). Par rapport aux fréquences seules, −0,222 point [−0,379 ; −0,066]. Brier du candidat 0,245699, CUT 0,245642. La fragilité mesurée existe mais n'améliore pas la direction dans ce test exploratoire. La réserve n'a pas été ouverte.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/erasejoint_h1.py) · [Métriques et empreintes](metrics.json). Deux exécutions CPU identiques (1,51 et 1,48 s temps réel), sorties par origine privées. Commande depuis la racine du poste de recherche : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar python -m research.token_grammar.erasejoint_h1 exotic774/a`, puis `b`. Fixture brute d'effacement et invariance au futur vérifiées.
