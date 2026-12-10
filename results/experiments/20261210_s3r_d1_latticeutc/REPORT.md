# J+1 · LATTICE-UTC : le gain apparent disparaît après correction
En utilisant les vraies journées UTC, LATTICEGATE donne **53,208 %** contre **54,521 % TWIN**, et non les 55,657 % du découpage arrêté une heure trop tôt. À étiquettes, dates, seuils et apprentissage inchangés, cette correction change **184 décisions** par rapport au score d’origine, sur 1 826 dates. Le nombre de fermetures passe de 1 448 à 1 476.

L’écart contre TWIN atteint −1,313 point, IC mensuel [−3,063 ; +0,495] points ; Brier 0,247778 contre 0,247736. La tête par deux prototypes passe à 52,775 %. L'avantage exploratoire ne tient pas au changement de convention d’heure. Le résultat d’origine reste disponible pour la fenêtre décalée, mais ne justifie ni confirmation ni optimisation des poids pour cet horizon.

Protocole préenregistré avant calcul. Deux rejouages identiques, aucun ordre ni réserve. Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/latticeutc_d1_871.py /tmp/latticeutc871`.
