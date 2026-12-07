# D1-333 QUANTLOSS — arrondir les tokens change des décisions, pas le score établi

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/quantloss_d1.py) · [Agrégats](metrics.json) · [Codec](../20261207_s3r_d1_tokenbudget/REPORT.md)

Conserver huit fragments fixes. Ne modifier que la précision des quatre ratios, pas l'alphabet du signe, la durée ou l'âge observable. La reconstruction des bits revient exactement sur le niveau prévu ; l'erreur moyenne est de 2,87 à 5,73 points selon le ratio d'origine. Le témoin résiduel reçoit seulement la différence entre chaque ratio et sa reconstruction, et le témoin minimal les neutralise.

| Bras | Précision directionnelle équilibrée | Perte de prévision, bits/origine |
|---|---:|---:|
| TWIN | 54,521 % | 0,993464 |
| Flottants complets | 52,690 % | 0,996881 |
| Reconstruction à huit niveaux | 52,715 % | 0,996764 |
| Résidus d'arrondi | 52,826 % | 0,994328 |
| Signe, durée et âge | 52,487 % | 0,994267 |

L'arrondi change **68 décisions sur 1 826** par rapport aux flottants, mais l'écart de +0,025 point (IC95 mensuel [−0,863 ; +0,936]) ne confirme ni gain ni équivalence. Aucun bras au-dessus de TWIN. À précision quantifiée identique, la compression de TOKENBUDGET ne change pas les données décodées ; ici le contraste est entre avant et après quantification, pas entre deux stockages identiques. Ne pas choisir un nouvel arrondi sur ce lot.

Bitstamp 2017–21, 1 706 origines ajustées, 20 jours embargo, 90 TRAIN minimum, 2 000 rééchantillonnages mensuels (seed 20261207). Deux répétitions exactes, réserve fermée. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/quantloss_d1.py daily333/a`.
