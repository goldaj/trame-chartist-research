# H1-1285 · Deux réparations rythmiques disjointes

**55,729 %** contre **55,714 %** CUT, écart +0,015 point (IC95 % par mois [−0,075 ; +0,105]). Masquer la multiplicité donne exactement le même score global. Coût et durée seuls 55,727 %, histogramme 55,720 %, égalité de coût seule 55,685 %. Le routage sur fermetures 55,708 % reste sous CUT. Aucun gain établi.

1 048 fermetures sur 43 800 origines (2,39 %), 737 / 175 / 136 à 6/7/8 lettres ; TRAIN long 885. Le témoin des positions forcées ferme 8 112 fois et donne 55,727 %. Scores candidat 55,641 % TRAIN court, 55,328 % étendu. Ne pas traiter les petites différences ou la sélection de support comme preuve de pouvoir de prévision.

Fixture Python exhaustive et contrôle des suffixes, deux sorties identiques : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python research/token_grammar/periodic_repair_disjoint_h1_1285.py sortie`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/periodic_repair_disjoint_h1_1285.py). Pas d’accès à la réserve ni de promotion.
