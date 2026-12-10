# D1-861 · WICKSHIELD ouvert : les voisins proches n’aident pas

La version ouverte décrit les six dernières bougies H2 sans attendre de preuve de deux motifs disjoints. Elle couvre **1 826 dates** ; 644 préfixes (35,27 %) ont au moins un motif validé et 11 ont déjà deux motifs disjoints. La prévision ne filtre ni les uns ni les autres.

| Variante, TRAIN long | Précision équilibrée |
|---|---:|
| TWIN | 54,521 % |
| Voisins proches, vrai préfixe | 51,612 % |
| Voisins proches, contenu seul | 51,494 % |
| Voisins proches, intérieur permuté | 50,324 % |
| Ridge, vrai préfixe | 53,249 % |
| Ridge, contenu seul | 53,139 % |
| Ridge, intérieur permuté | 53,647 % |

Le principal change 487 décisions : Δ −2,908 points, IC mensuel apparié [−5,408 ; −0,323], Brier 0,248060 contre 0,247736. La comparaison croisée ne soutient ni l’ordre réel ni la tête par voisins : le vrai préfixe ne bat pas TWIN avec l’un ou l’autre décodeur. Couverture complète, mais pas de gain ; aucune sélection ultérieure ni confirmation.

[Protocole avant fit](PROTOCOL.md) · [Code](../../../research/token_grammar/wickopen_d1_861.py) · [Agrégats](metrics.json). Deux lectures identiques, réserve fermée. Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/wickopen_d1_861.py out/wickopen`.
