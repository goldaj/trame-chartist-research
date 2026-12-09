# H1-835 · QUEUEDUEL

**L’ordre d’appariement change la ponctuation, pas la qualité de prévision.** Un mouvement peut annuler exactement un mouvement opposé en attente, d'une amplitude comparable. Les deux lectures diffèrent uniquement par l’ordre de priorité (plus ancien ou plus récent). On ferme au premier désaccord sur la quantité qui reste, pas sur l’identité des partenaires. La fixture fait diverger les partenaires à la troisième minute et les quantités à la quatrième ; le suffixe ne recalcule pas le token. Si toutes les amplitudes sont compatibles et seuls les signes importent, le nombre résiduel est la valeur absolue du cumul des signes, quel que soit le choix du partenaire : zéro fermeture sur 4 096 trajectoires simulées et sur l’historique étudié.

**43 795 heures appariées**, 2017–21 ; TRAIN court **17 416** (2 436 fermetures) et long **34 619** (4 335 fermetures) 2013–16. Ordre des partenaires distinct dans **42 261** fenêtres (96,50 %, médiane 10 min), quantité restante distincte dans **18 742** (42,79 %, médiane 18 min), contre **1 120** (2,56 %, médiane 25 min) à 5 minutes. Ce dernier contrôle n’égalise pas la couverture de fermeture.

| Règle | TRAIN court | TRAIN long | Choix changés (long) |
|---|---:|---:|---:|
| CUT apparié | 55,716 % | 55,716 % | 0 |
| Quantité restante différente, minute | 55,706 % | 55,703 % | 295 |
| Quantité restante différente, 5 min | 55,704 % | 55,718 % | 17 |
| Premier partenaire différent, minute | 55,716 % | 55,705 % | 165 |
| Signes seuls, sans fermeture | 55,716 % | 55,716 % | 0 |

BA équilibrée. M1 long moins CUT = −0,013 point, IC apparié par mois 95 % [−0,085 ; +0,064] points. Sur les **43 800 origines** : **55,701 %** contre **55,714 %**. Aucune valeur prédictive démontrée malgré 295 choix modifiés. [Brier et agrégats](metrics.json), [protocole préalable](PROTOCOL.md), [code](../../../research/token_grammar/queueduel_h1_835.py). Deux exécutions donnent le même agrégat et la même archive privée de prédictions à l’octet ; aucun prix ou résultat individuel n’est publié. Réserve 2022–26 fermée ; aucun ordre. Or non testé ici.

Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/queueduel_h1_835.py <sortie>`.
