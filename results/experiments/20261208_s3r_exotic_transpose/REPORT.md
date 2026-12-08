# H1-493 TRANSPOSE — rapprocher les textes corps et mèches ne prédit pas mieux

Sur 43 800 origines Bitstamp H+1 (2017–21 ; 43 056 ajustables), autoriser des échanges entre voisins explique en moyenne **38,87 %** des désaccords corps–mèches, contre **25,60 %** avec appariement fixe et **34,49 %** avec les accents de mèches déplacés. Un échange est trouvé dans 87,68 % des fenêtres ajustables. Les quatre traits diffèrent de l'appariement fixe dans 56,68 % des fenêtres.

| Variante | Exactitude équilibrée | Brier | Décisions changées vs CUT |
|---|---:|---:|---:|
| CUT | 55,714 % | 0,245642 | 0 |
| Transpositions libres | 55,718 % | 0,245665 | 492 |
| Paires fixes | 55,692 % | 0,245666 | 456 |
| Mèches décalées | 55,675 % | 0,245659 | 473 |
| Marges seules | 55,732 % | 0,245658 | 398 |

Écart face à CUT : +0,004 point, intervalle apparié mensuel à 95 % [−0,095 ; +0,109]. Face aux paires fixes : +0,026 point [−0,041 ; +0,090]. Face aux mèches décalées : +0,043 point [−0,029 ; +0,113]. Réduire les désaccords entre les deux représentations n'établit ni gain de direction ni meilleur Brier. Aucune conclusion sur l'ordre réel intrabougie ou le prochain symbole. G1/G2/CX96 restent des repères historiques, non réajustés dans ce test.

[Protocole](PROTOCOL.md), [paramètres et empreintes](metrics.json), [code](../../../research/token_grammar/transpose_h1.py). Collision artificielle à marges égales, vérification exhaustive de l'optimum sur toutes les paires de mots binaires de longueur quatre et test causal. Deux lancements aux agrégats et vecteurs locaux identiques octet pour octet ; aucun accès à la réserve.

```sh
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python research/token_grammar/transpose_h1.py exotic493/a
```
