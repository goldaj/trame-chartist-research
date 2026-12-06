# Cycle 70 · EPILOGUE : apprendre si le mouvement se prolonge après H1

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/a12ee9f6c78248a1e9c34edc3ff2bba87a5ac443/research/s3r_exotic/PROTOCOL_70_EPILOGUE.md). Pendant l'entraînement, le modèle distingue quatre états : hausse ou non-hausse au premier pas, puis maintien ou inversion au deuxième. Au test, on évalue la même hausse stricte H1 en additionnant les deux probabilités correspondantes, sans consulter la direction à t+2.

| Variante | Direction H1, précision équilibrée |
|---|---:|
| Constante | 50,00 % |
| ORBIT-4 + heure | 55,01 % |
| PIVOT | 55,54 % |
| CUT-Ridge d'origine | **55,71 %** |
| CUT, softmax binaire | 55,51 % |
| EPILOGUE, 2 pas réels en TRAIN | 55,43 % |
| Quatre états, maintien permuté en TRAIN | 55,46 % |
| Quatre états, amplitude H1 en TRAIN | 55,42 % |

EPILOGUE fait −0,281 point face à CUT (IC apparié 95 % −0,487 à −0,071) et −0,081 face au même entraînement binaire (IC −0,222 à +0,058). Il ne bat CUT ni le témoin permuté dans aucune des cinq années. Brier 0,245859, contre 0,245642 pour CUT. Le critère préspecifié échoue : apprendre le maintien ensuite n’améliore pas la direction initiale dans ce test.

BTC/USD Bitstamp, 43 800 origines, cinq plis annuels 2017–21; mêmes cas TRAIN éligibles dans les quatre bras softmax, aucun cas test retiré, aucune réserve ouverte. Fixture des quatre états, des lacunes, du gel des étiquettes et de la permutation; deux exécutions identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. [IC, Brier et provenance](metrics.json), données par cas hors Git.
`OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.epilogue --out exotic70`

**Suite possible :** vérifier si l’amélioration descriptive des probabilités par CAIRN est régulière ou cantonnée à quelques mois. Analyse appariée sur archives, sans nouvel entraînement, avec CUT, PIVOT, les versions non pondérées et ARC, puis nouveau mécanisme de grammaire. Ne pas traiter Brier comme une hausse de précision directionnelle.
