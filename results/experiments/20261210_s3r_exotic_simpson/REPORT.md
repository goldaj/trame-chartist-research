# H1-955 · SIMPSON-TEMPO
Le mot se ferme quand le lien entre le corps et le volume a le même signe dans les deux moitiés temporelles mais le signe opposé sur leur réunion. Le pilote qualifie la séparation chronologique, différente de [SIMPSONCUT H1-829](../20261209_s3r_exotic_simpsoncut/REPORT.md) qui stratifiait par symbole précédent ; même principe et pas de nouveau numéro de grammaire.

737 fermetures sur 43 800 origines, contre 28 848 si l’accord local suffit et 180 après stratification paire/impaire. Avec 61 décisions changées, le bras principal donne **55,721 %** contre **55,714 % CUT**, IC apparié [−0,024 ; +0,039] point ; Brier pratiquement identique. Aux mêmes frontières sans les corrélations, 55,714 %. Sans inversion agrégée, 55,662 % ; strates intercalées 55,719 % ; grille fixe 55,679 %. Aucun gain établi, la fermeture stricte couvre moins de 2 % des origines.

Source Bitstamp épinglée, aucun accès à la réserve ni inférence causale. Deux répétitions identiques. Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/simpson_h1_955.py /tmp/simpson955`.
