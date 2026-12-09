# H1-771 · INVENTORYRELEASE — pas de nouveau signal horaire établi

Six annonces pré-2017 ajustent un seul coefficient par bras, avec embargo nominal strict. Puis 57 annonces en 2017–21, une seule origine chacune. L'origine retardée garde les mêmes annonces mais prédit l'heure suivante, donc une cible et un repère de base différents.

| Exactitude équilibrée | Première H1 admissible | +1 h |
|---|---:|---:|
| CUT | 61,818 % | 51,151 % |
| Contraste auto−hors auto, amplitude | 64,091 % | 51,854 % |
| Signe du contraste | 59,805 % | 51,854 % |
| Détail total | 61,818 % | 51,854 % |
| Contraste de l'édition précédente | 66,104 % | 47,506 % |

Candidat principal : **2 corrections et 1 dégradation**, +2,27 points sur annonces (IC 95 % par trimestre **[−2,63 ; +7,68]**). Le témoin périmé fait mieux en brut au premier horaire. À +1 h, une correction et une dégradation pour le candidat, +0,70 point (IC **[−3,57 ; +5,36]**). Sur les **43 800 origines** avec repli CUT : **55,717 % vs 55,714 %** ; trois décisions modifiées. Brier principal sur annonces : 0,236697 contre 0,235248 CUT, aucune amélioration de calibration. Le score ponctuel supérieur à 60 % sur le sous-lot ne remplace jamais l'objectif sur l'ensemble des heures.

Vérifications des dates, empreintes et coefficients scellés sans publication de poids, deux replays privés/agrégés identiques. Aucun ordre ni accès à la réserve.

```sh
export PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m research.token_grammar.inventoryrelease_h1_771 exotic771/a
python -m research.token_grammar.inventoryrelease_h1_771 exotic771/b
cmp exotic771/{a,b}/metrics.json
cmp exotic771/{a,b}/private_predictions.npz
cmp exotic771/{a,b}/selection.json
```
