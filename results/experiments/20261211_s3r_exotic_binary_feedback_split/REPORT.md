# H1-1155 — Deux voies cessent de partager une loi XOR

Deux rejeux identiques, métriques et sorties privées. La fixture retrouve 93 756 clôtures. Sur BTC, **15 163 clôtures**, dont 3 935 fenêtres disjointes au pas maximal. Le surcoût commun vaut une erreur sur 14 086 (92,9 %), deux sur 1 077 (7,1 %). TRAIN principal : 11 984 clôtures.

| Bras sur 43 800 origines | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| Trois retards, global | 55,699 % |
| Surcoût et profondeur masqués, global | 55,679 % |
| Deux retards, global | 55,665 % |
| Durée, global | 55,693 % |
| Trois retards, aux clôtures | 55,699 % |
| Durée, aux clôtures | 55,706 % |

Écart global à CUT −0,016 point, IC par mois [−0,115 ; +0,081]. Le troisième retard et le surcoût distinguent les règles dans les séquences ; leur effet sur les décisions de marché n’apporte pas de gain robuste, et le routeur durée seule reste devant celui à trois retards. Nouveau découpage, pas de signal établi.

Reproduction : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/token_grammar/binary_feedback_split_h1_1155.py sortie`. Réserve fermée.
