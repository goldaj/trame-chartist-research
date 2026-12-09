# H1-787 · PROTOSPREAD

Un vocabulaire de prototypes appris sans labels est bien utilisé hors apprentissage : chaque mois d'évaluation voit les 8 ou 32 prototypes servir au moins une fois. Mais choisir les mots éloignés les uns des autres représente médiocrement les formes courantes : distance moyenne au plus proche **50,41 % contre 50,03 %** pour huit mots simplement espacés dans le passé ; **45,46 % contre 44,30 %** pour trente-deux.

| Variante | 8 prototypes | 32 prototypes |
|---|---:|---:|
| Vecteur de distances | 55,589 % | 55,566 % |
| Identité du plus proche | 55,493 % | 55,551 % |
| Prototypes espacés dans le passé | 55,633 % | 55,632 % |

Marges seules **55,600 %** ; CUT **55,714 %**. Différence de 499 décisions entre les deux vecteurs à 32 prototypes, qui ne se traduit pas en avantage directionnel. Écart du vecteur à 32 contre CUT **−0,148 point** (IC mensuel [−0,319 ; +0,022]), Brier 0,245613 contre 0,245642 CUT et 0,245588 pour les prototypes espacés à taille égale. La diversité des centres ne garantit pas une bonne représentation des motifs courants, ni une meilleure prévision.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/protospread_h1.py) · [Métriques et empreintes](metrics.json), y compris corrections et dégradations sur 43 800 origines. Deux lectures CPU identiques (1,33 et 1,31 s), centres imbriqués et chronologie vérifiés. `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar python -m research.token_grammar.protospread_h1 exotic787/a`, puis `b`. Prédictions individuelles privées, réserve fermée.
