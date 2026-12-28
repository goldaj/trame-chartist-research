# Prior admissible après alias durée–désaccord H+1

Préenregistrement `2f61d61555ee914bea3412cc2721e74e49b62b69`, 26 244 fixtures, 209 952 préfixes, 16 SHA, 42 cellules admissibles sur 144 ; tous les cas TRAIN et DEV satisfont le masque. Observées TRAIN 37 C / 38 P. 14 évaluations, 4/4 scores nominaux précédents reproduits. 

| Bras | Août–sept. BA % | Nov.–déc. BA % | NLL août–sept. | NLL nov.–déc. |
|---|---:|---:|---:|---:|
| LAST | 54.907 | 57.060 | 0.6886583 | 0.6832966 |
| C-NOMINAL | 54.898 | 57.060 | 0.6923566 | 0.6849785 |
| C-LEGAL | 54.898 | 57.060 | 0.6923393 | 0.6849745 |
| C-EQUALCELL | 54.898 | 57.060 | 0.6923566 | 0.6849785 |
| P-NOMINAL | 54.313 | 57.528 | 0.6920431 | 0.6842306 |
| P-LEGAL | 54.313 | 57.528 | 0.6920379 | 0.6842280 |
| P-EQUALCELL | 54.313 | 57.528 | 0.6920431 | 0.6842306 |

**Aucune décision n'est modifiée par LEGAL ou EQUALCELL** sur les deux fenêtres (2906 origines × quatre comparaisons). LEGAL change au maximum la probabilité équilibrée de C de 0,798 pp première fenêtre et 0,262 seconde, P 0,0217 pp ; EQUALCELL environ 0,000166 pp. Les très légères améliorations NLL ne surpassent pas LAST. La réduction du prior n'améliore pas la direction dans cet essai, bien qu'elle évite la masse impossible. Aucun réglage supplémentaire sur ces dates. Les 42 états sont un sur-ensemble admissible par l'identité, pas une preuve de réalisabilité intégrale; 37/38 occupés TRAIN. Pas de nouveau prix, poids ni décisions individuelles; réserve fermée, CUT non apparié. Reproduction `python run.py Q1Q2_DIR Q3_DIR Q4_DIR DEV_DIR`; hashes dans code.