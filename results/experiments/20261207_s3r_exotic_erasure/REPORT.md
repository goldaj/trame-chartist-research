# H1-381 ERASURE — annulation de couples inverses

[Protocole](../../../research/s3r_exotic/PROTOCOL_381_ERASURE.md) · [Code](../../../research/token_grammar/erasure_h1.py) · [Mesures](metrics.json)

| Bras | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| Pile, ordre chronologique | 55,691 % |
| Même histogramme, mot trié | 55,740 % |
| Même histogramme, ordre permuté | 55,682 % |

Sur 43 800 origines, la pile modifie 80 décisions. Face à CUT : −0,023 point, IC95 apparié par mois [−0,062 ; +0,016]. Brier 0,245641 contre 0,245642 ; aucune amélioration établie. Le tri est un témoin, pas un nouveau repère. La fixture montre bien que la pile dissocie deux mots à histogramme égal, mais aucune preuve que ce mécanisme soit utile à la prévision du BTC.

Contrôles de lacune, invariance d'unité et d'édition future ; deux relectures CPU, agrégats et sorties privées identiques. Réserve fermée. Commande : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.erasure_h1 --out exotic381`.
