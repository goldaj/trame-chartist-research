# D1-299 WHOLEFUSION — sept familles en même temps

[Protocole et manifeste gelés](../../../research/token_grammar/PROTOCOL_WHOLEFUSION_20261207.md) · [Code](../../../research/token_grammar/wholefusion.py) · [Mesures](metrics.json)

23 sorties, 1 826 origines dont 1 706 ajustables. Familles : rythmes, marchés/financement, macro, chaîne, multi-échelles, géométrie, découpages/modèles. Fusion des marges et non réentraînement de toutes les architectures.

| Bras | Précision équilibrée |
|---|---:|
| TWIN | 54,521 % |
| Moyenne à poids égaux des sept familles | 54,054 % |
| Ridge sur toutes les sorties | 53,046 % |
| Ridge sur sept moyennes | 53,308 % |
| Toutes les sorties + 21 interactions | 52,080 % |
| Même architecture décalée de sept jours | 52,775 % |

Le mélange interactif corrige **150** décisions et en dégrade **193**. Écart de **-2,441 point** face au repère (IC95 de -4,449 à -0,416). Brier 0.248620 contre 0.247736 ; ni bonne calibration marginale ni diversité ne sont une preuve de gain directionnel. Les décisions de chaque représentation et les cibles restent alignées, témoins et résultats négatifs publiés.

Pas de sortie compatible de S&P/GLD/M2, des adjudications, du halving, ou de la campagne séparée à cinq découpages dans ce mélange. Cela ne teste pas l'hypothèse qu'une fusion end-to-end apprenne une interaction absente des prévisions unitaires. Aucun jeu réservé ouvert. Deux relectures CPU exactes ; reproduction à partir des bundles privés épinglés avec `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.wholefusion --horizon D1 --out out/d1-299`.
