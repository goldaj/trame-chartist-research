# D1-857 · BITGAIN : petit écart favorable, non établi
Sur **1 826 origines**, la coupe au premier gain de deux bits ferme **210** fenêtres (11,50 %), avec 122 exemples d’ajustement TRAIN long. Les autres origines conservent TWIN.

| Variante | Précision équilibrée sur toutes les origines |
|---|---:|
| TWIN | 54,521 % |
| BITGAIN, TRAIN long | 55,072 % |
| BITGAIN, TRAIN court | 54,851 % |
| Même frontière, durée seule (long) | 54,537 % |
| Même frontière, ordre interne modifié (long) | 54,758 % |
| Préfixe fixe de six H2 (long) | 54,165 % |

**+0,551 point** et 89 décisions modifiées contre TWIN. L’IC 95 % apparié mensuel **[−0,412 ; +1,523] point** recouvre zéro. Brier 0,247319 contre 0,247736. La piste mérite un témoin temporel supplémentaire, pas un réglage à partir de ce résultat : aucune amélioration confirmée et l’objectif de 60 % n’est pas atteint.

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/commit/d2e49cfbcb60ef895af177333bedf3182a4d1b5c) · [Code](../../../research/token_grammar/bitgain_d1_857.py) · [Agrégats](metrics.json). Table exacte épinglée, témoins synthétiques et contrôle rationnel sur échantillons, deux relectures CPU identiques. Réserve 2022–26 fermée. Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/bitgain_d1_857.py out/bitgain`.
