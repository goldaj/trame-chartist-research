# D1-724 CROSSLEXCLOCK · Un lexique local peut mieux deviner le mot sans mieux lire la direction
 
Chaque fenêtre apprend ses transitions dans ses **72 premières heures**, puis prédit les **24 symboles H1** suivants à partir de la lettre déjà observée. Le dictionnaire est figé pendant ces 24 heures. Contrairement à [D1-632](../20261208_s3r_d1_scalelexicon/REPORT.md), ce dictionnaire local se reconstruit à chaque origine causale et le transfert va de H2 vers H1. L’exercice des symboles n’est pas une prévision de BTC à J+1.
 
| Lecture | Prochain symbole : exactitude sur fenêtres ajustées | Bits par symbole (moins est mieux) | Direction J+1 sur 1 826 jours |
|---|---:|---:|---:|
| Unigramme H1 | 25,57 % | 2,035 | 53,258 % |
| Transitions H1 | 26,11 % | 2,147 | 53,326 % |
| Transitions H2 → H1 | 26,12 % | 2,273 | 53,317 % |
| Mélange H1/H2 | 26,41 % | 2,125 | 52,792 % |
| Témoin H2 inversé | 25,41 % | 2,280 | 53,657 % |
| TWIN | — | — | 54,521 % |
 
Le mélange devine davantage de symboles au classement strict, mais a une perte logarithmique supérieure à celle des fréquences seules. Les 40 944 évaluations viennent de 1 706 fenêtres et les dictionnaires réutilisent des heures : elles ne constituent pas autant d’observations indépendantes. Le transfert H2→H1 fait 48 corrections et 68 dégradations directionnelles face à TWIN.
 
**Variante or, 337 mêmes jours : 55,943 % BTC/PAXG contre 51,955 % BTC/USDT et 56,785 % TWIN.** Écart or–USDT +3,988 points, IC95 % par mois **−1,255 à +9,348**. Brier 0,248507 contre 0,250331 en USDT et 0,249145 pour TWIN sur ce support. Résultat exploratoire, pas de gain établi et aucune nouvelle référence. Même cible BTC/USD, pas de cours avant le listing PAXG, aucune sélection sur la période évaluée. Deux sorties métriques et deux archives privées identiques octet pour octet ; aucun prix ou résultat individuel republié. Réserve fermée, aucun ordre.
 
[Protocole](PROTOCOL.md) · [Métriques et provenance](metrics.json) · [Code](../../../research/token_grammar/crosslexclock_d1_724.py) : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/crosslexclock_d1_724.py cross724/a`.
