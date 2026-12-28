# Transfert H+1 de la diffusion Hamming

Préenregistrement `53cbc5712b7d50f495797940e7618beead5e4e06`, 504 fixtures de convolution, 16 SHA, 8726 TRAIN 2018, deux fenêtres 1430 DEV, 2584/4096 cellules historiques occupées. 185/138 mots DEV absents TRAIN. 14 évaluations, tous témoins appariés. 

| Bras | Août–sept. BA % | Nov.–déc. BA % | Correctes nettes vs LAST | Borne delta BA pp |
|---|---:|---:|---:|---:|
| LAST | 55.122 | 56.861 | 0 / 0 | 0.000 / 0.000 |
| LOOKUP | 51.055 | 53.070 | -65 / -56 | -6.584 / -6.656 |
| DIFF25 | 53.440 | 56.383 | -25 / -7 | -3.061 / -1.760 |
| DIFF50 | 55.597 | 57.072 | 6 / 3 | -0.718 / -0.769 |
| LOCK25 | 54.348 | 57.013 | -12 / 2 | -1.832 / -0.904 |
| LOCK50 | 55.122 | 56.861 | 0 / 0 | 0.000 / 0.000 |
| REV-LOCK50 | 55.122 | 56.861 | 0 / 0 | 0.000 / 0.000 |

LOOKUP NLL1,34869/1,34954 → DIFF50 .687882/.684906, LOCK50 .687640/.682381, LAST .688151/.683773. DIFF50 améliore BA nominalement dans les deux fenêtres (55,597/57,072 contre55,122/56,861), +6/+3 bonnes réponses nettes, bornes −0,718/−0,769 pp; aucun gain robuste. LOCK50 et REV-LOCK50 reproduisent intégralement les décisions LAST sur 2860 origines, bien que leurs NLL diffèrent; la permutation du suffixe donne même une NLL légèrement meilleure. L'identité de décision n'est pas affirmée pour tous les 4096 mots non observés dans DEV. Le lissage retire l'essentiel de l'excès de confiance du dictionnaire rare, mais ne confirme pas l'utilité des champs complexes. Pas de réglage supplémentaire sur les dates explorées, CUT non apparié, réserve fermée, Bitstamp historique préexistant recherche non commerciale. Code et agrégats uniquement. Rejouer `python run.py Q1Q2_DIR Q3_DIR Q4_DIR DEV_DIR`; hashes dans code.