# H1-944 · BITGAIN : le gain de codage ne se transfère pas en gain directionnel établi
La règle quotidienne est appliquée aux lettres horaires, sans changer l’horloge de prévision. Il y a **4 194** fermetures sur **43 800 origines** (9,58 %, médiane 9 h), 3 368 en TRAIN long. Les plats font avancer l’horloge sans modifier les compteurs.

| Variante | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| BITGAIN, TRAIN long | 55,726 % |
| BITGAIN, TRAIN court | 55,726 % |
| Durée seule, TRAIN long | 55,714 % |
| Intérieur permuté, TRAIN long | 55,723 % |
| Frontière fixe à 12 h, TRAIN long | 55,596 % |

**+0,011 point**, IC 95 % apparié mensuel **[−0,026 ; +0,050]**, 45 corrections et 40 dégradations. Brier 0,245647 contre 0,245642 ; le témoin permuté donne presque la même précision, avec 4 984 fermetures (pas appariées en couverture). Aucune supériorité établie, aucun nouveau mécanisme canonique, ni validation indépendante.

Vérification : 192 préfixes ternaires comparés aux probabilités exactes, invariance après fermeture sur fixture et deux sorties identiques. [Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/bitgain_h1_944.py) · [Agrégats](metrics.json). Réserve fermée. Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/bitgain_h1_944.py out/bitgain`.
