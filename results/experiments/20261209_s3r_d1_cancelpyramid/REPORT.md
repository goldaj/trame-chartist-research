# D1-701 · CANCELPYRAMID

L'annulation de mouvement mesurée aux échelles de 2, 4, 8, 16 et 32 h vaut en moyenne **28,72 %, 21,73 %, 13,95 %, 9,59 % et 7,10 %** de la variation horaire initiale. La somme rejoint la variation initiale moins le mouvement net absolu ; chaque étage affine le portrait sans ajouter de variation. Encoder le signe du mouvement qui subsiste après annulation change 51 directions par rapport au socle et n'améliore pas le score.

| Variante | Exactitude équilibrée sur 1 826 jours | Corrections / dégradations |
|---|---:|---:|
| TWIN | 54,521 % | 0 / 0 |
| Annulations non signées et rendements (socle) | 54,385 % | 30 / 33 |
| Annulations orientées | 54,173 % | 36 / 42 |
| Orientation sur rendements décalés | 54,571 % | 41 / 41 |
| Signes des parents ajoutés au socle | 53,342 % | 110 / 132 |

Écart du candidat −0,347 point contre TWIN (IC mensuel [−1,275 ; +0,615]) ; Brier 0,247852 contre 0,247736. L'ordre réarrangé fait mieux en brut, sans preuve de gain. C'est l'orientation des annulations qui est testée, pas une mesure des flux.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/cancelpyramid_d1.py) · [Métriques et empreintes](metrics.json). Deux lectures exactes (0,53 et 0,52 s) : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar python -m research.token_grammar.cancelpyramid_d1 daily701/a`, puis `b`. Même chronologie, causalité et conservation vérifiées, réserve fermée.
