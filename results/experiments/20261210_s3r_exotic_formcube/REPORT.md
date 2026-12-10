# H1-945 · FORMCUBE : trois compositions égales, trois formes distinctes

Sur **43 800 origines** horaires, le découpage ferme 464 fois (1,06 %) : **108 à neuf lettres**, palier où la règle est l’alias central exact, et **356 à douze**, palier où cet alias ne suffit pas. TRAIN long : 253 fermetures, TRAIN court : 130. Le témoin à neuf lettres seul n’a que 30 émissions TRAIN court et se replie sur CUT.

| Variante | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| FORMCUBE, TRAIN long | 55,712 % |
| FORMCUBE, TRAIN court | 55,716 % |
| Comptes égaux sans contrainte de forme, TRAIN long | 55,730 % |
| Miroirs autorisés, TRAIN long | 55,721 % |
| Palier neuf seul, TRAIN long | 55,710 % |
| Fenêtre fixe, TRAIN long | 55,696 % |

Le long corrige 7 directions et en dégrade 8 ; Δ −0,002 point, IC apparié [−0,019 ; +0,014]. Brier 0,245643 contre 0,245642. Les comptes seuls ont 2 431 fermetures et ne constituent pas un témoin de couverture identique : rien ne permet d’attribuer un gain à la contrainte d’ordre. Aucun ajustement du seuil après le test, aucune confirmation.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/formcube_h1_945.py) · [Agrégats](metrics.json). Vérifié sur 2 048 fenêtres synthétiques et un suffixe perturbé ; deux lectures CPU donnent des sorties identiques. Réserve fermée. Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/formcube_h1_945.py out/formcube`.
