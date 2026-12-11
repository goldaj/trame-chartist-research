# H1-1314 · Le renversement de phase n’améliore pas CUT

Sur **43 800 origines** : coupure de phase **55,540 %**, CUT **55,714 %**, histogramme **55,672 %**, lecture à fenêtre fixe **55,627 %**, ordre permuté **55,634 %**, durée seule **55,587 %**. Delta primaire **−0,175 point**, IC95 % mensuel **[−0,292 ; −0,055]**. 890 décisions diffèrent ; **16 451** fenêtres ferment. Les amplitudes peuvent varier à contenu brut identique, mais ni leur inversion lue ici ni son enrichissement ne battent le repère.

La fixture montre l’inversion au deuxième bloc et que modifier le bloc suivant ne change aucun champ de la frontière déjà émise ; son dénominateur est calculé seulement sur le préfixe. Deux relectures via `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python research/token_grammar/m1_phase_envelope_h1_1314.py SORTIE`. Réserve fermée.

[Protocole](PROTOCOL.md) · [Métriques](metrics.json).