# D1-854 · PALIRUN : un palindrome qui tolère les répétitions
Ne pas compter deux bougies de même type consécutives comme deux lettres. Dans cette lecture, fermer au premier motif A B C B A à trois types distincts. La dernière A ferme à son arrivée, sans utiliser la durée future de cette suite. Les contrôles séparent la fusion des répétitions, le miroir et le contenu du mot.

| Variante | Précision équilibrée sur 1 826 origines |
|---|---:|
| TWIN | 54,521 % |
| Palindrome compressé, TRAIN 2013–16 | 53,648 % |
| Palindrome compressé, TRAIN 2015–16 (secondaire) | 53,716 % |
| Même frontière, sans contenu (long) | 53,978 % |
| Palindrome non compressé (long) | 53,589 % |
| Retour à A, sans exigence de miroir (long) | 53,037 % |

**1 219** fermetures (66,76 %), contre **669** sans fusion. La principale change 94 décisions. Écart de **−0,873 point**, IC 95 % apparié mensuel **[−1,770 ; +0,008] point**. Brier 0,247695 contre 0,247736 ; le faible écart de Brier n'inverse pas la conclusion sur la direction. La compression change bien le découpage mais rien ne justifie de promouvoir ce modèle. Réserve 2022–26 fermée.

Protocole [prépublié](https://github.com/goldaj/trame-chartist-research/commit/4427738d7b4a331c8834652859e8f38b63a27e65) avant ajustement. Deux exécutions CPU identiques. [Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/palirun_d1_854.py) · [Agrégats](metrics.json). Rejouer depuis le dépôt préparé : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/palirun_d1_854.py out/palirun`.
