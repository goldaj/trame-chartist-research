# H1-379 WHOLEFUSION — sept familles en même temps

[Protocole et manifeste gelés](../../../research/token_grammar/PROTOCOL_WHOLEFUSION_20261207.md) · [Code](../../../research/token_grammar/wholefusion.py) · [Mesures](metrics.json)

22 sorties, 43 800 origines dont 42 360 ajustables. Familles : rythmes, marchés/financement, macro, chaîne, multi-échelles, géométrie, découpages/modèles. Fusion des marges et non réentraînement de toutes les architectures.

| Bras | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| Moyenne à poids égaux des sept familles | 55,622 % |
| Ridge sur toutes les sorties | 55,637 % |
| Ridge sur sept moyennes | 55,629 % |
| Toutes les sorties + 21 interactions | 55,650 % |
| Même architecture décalée de sept jours | 55,654 % |

Le mélange interactif corrige **677** décisions et en dégrade **716**. Écart de **-0,064 point** face au repère (IC95 de -0,223 à 0,088). Brier 0.245524 contre 0.245642 ; ni bonne calibration marginale ni diversité ne sont une preuve de gain directionnel. Les décisions de chaque représentation et les cibles restent alignées, témoins et résultats négatifs publiés.

Pas de sortie compatible de S&P/GLD/M2, des adjudications, du halving, ou de la campagne séparée à cinq découpages dans ce mélange. Cela ne teste pas l'hypothèse qu'une fusion end-to-end apprenne une interaction absente des prévisions unitaires. Aucun jeu réservé ouvert. Deux relectures CPU exactes ; reproduction à partir des bundles privés épinglés avec `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.wholefusion --horizon H1 --out out/h1-379`.
