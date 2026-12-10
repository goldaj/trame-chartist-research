# H1-941 · JOINCERT : le certificat conjoint ferme presque toujours à trois lettres
La coupe intervient quand chaque voix laisse plusieurs phases possibles mais qu'une seule phase d'origine est compatible avec les deux. Sur **43 800 origines**, 21 498 fenêtres ferment (49,08 %), dont **21 372 à trois heures** (99,41 % des émissions) et seulement 126 plus tard. Le témoin à appariement identité ne ferme pas sur la même quantité ni exactement aux mêmes heures (21 099 émissions, dont 141 tardives), malgré un histogramme identique sur le corpus synthétique.

| Variante | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| JOINCERT, TRAIN long | 55,706 % |
| JOINCERT, TRAIN court | 55,586 % |
| Limité aux trois premières lettres (long) | 55,706 % |
| Mêmes frontières, durée seule (long) | 55,714 % |
| Appariement témoin (long) | 55,538 % |

Le candidat change 182 décisions : 89 corrections pour 93 dégradations ; **−0,009 point** vs CUT, IC 95 % apparié mensuel **[−0,075 ; +0,056]**. Brier 0,245647 contre 0,245642. La rare partie adaptative ne se traduit pas par un gain mesurable contre le bras arrêté à trois lettres. Aucun gain directionnel établi ; ne pas promouvoir le candidat ou retoucher son appariement sur ce lot.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/joincert_h1_941.py) · [Agrégats](metrics.json). Matrice de référence synthétique vérifiée sur 4 096 couples, deux exécutions CPU identiques. Reproduction depuis le dépôt préparé : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/joincert_h1_941.py out/joincert`. Réserve 2022–26 fermée.
