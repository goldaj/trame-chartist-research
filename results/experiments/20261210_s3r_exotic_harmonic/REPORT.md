# H1-975 · HARMONIC-ROOTS : trois équilibres simultanés ne battent pas CUT

Sur **43 800 origines** H+1, 7 604 fenêtres ferment sur la double racine en 1 et la racine en −1 du polynôme de signes. Le score primaire est **55,686 %** contre **55,714 %** CUT, écart −0,029 point (IC mensuel [−0,120 ; +0,054]). Pour le même TRAIN long : 55,674 % équilibre simple, 55,682 % avec moment, 55,677 % avec alternance, 55,670 % quand on saute les zéros, 55,662 % sans coupe. Le témoin à densité calibrée sur TRAIN donne 55,633 % avec 7 225 fermetures, et le TRAIN récent donne 55,629 % pour la règle primaire.

L’écart entre les horloges est petit en volume sur ces données (7 604 et 7 617 fermetures ; ce ne sont pas forcément les mêmes), malgré des exemples synthétiques distincts. Aucune variante ne bat CUT. Fixtures indépendantes, 35 044 / 17 524 heures TRAIN, deux replays privés, réserve fermée, une nouvelle règle au registre.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/harmonic_h1_975.py /tmp/harmonic975`.
