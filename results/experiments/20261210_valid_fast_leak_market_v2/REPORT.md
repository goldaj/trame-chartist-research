# VALID — pour cette coupe, même retenir le signe pendant un silence est superflu

Sur BTC, enlever le report d’un pas de la mémoire rapide ne change **aucune frontière** (43 800 origines H+1 et 1 826 J+1). Aucune des 43 704 et 1 817 fermetures ne survient pendant un silence. La raison est structurelle : au silence, la troncature peut affaiblir ou annuler un état, mais ne peut pas inverser son signe ; un premier désaccord strict ne peut donc pas naître au silence. Un accord strict ne peut pas y naître non plus. À chaque impulsion, le signe rapide est le signe de cette impulsion.

La frontière est donc **mémoire lente contre impulsion courante après accord**, même si la valeur numérique de la mémoire rapide reste une caractéristique possible. [Protocole corrigé](https://github.com/goldaj/trame-chartist-research/commit/cc51abef1c9c7b4b23cf7284598cb5b7f767b0f5), deux sorties identiques. La correction portait seulement sur un nom local de compteur ; aucun réentraînement et réserve fermée.
