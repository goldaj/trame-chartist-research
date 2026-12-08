# H1-524 RANKCLAUSE

Les cinq triplets sont classés en montée, descente, sommet, creux ou égalité. La permutation conserve les fréquences mais change les champs de transition sur 33 699/43 056 fenêtres (78,27 %). Aucun triplet neutre sur les fenêtres ajustées (l'égalité du corps est testée en fixture). Les transitions changent 117 décisions vs fréquences seules. BA 55,611 %, contre permutation 55,588 %, fréquences 55,571 %, marges 55,584 % et CUT 55,714 %. Écart contre CUT −0,103 point, IC95 blocs mois [−0,234 ; +0,029] ; contre permutation +0,023 [−0,038 ; +0,081]. Le témoin permuté a le meilleur Brier (0,245568 contre 0,245585). Les transitions ne sont pas un gain établi.

[Protocole avant examen](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/rankclause_h1.py). Corpus Bitstamp 2017–21 ; plis mensuels, seuil et repli du repère conservés. Comparaison exploratoire, réserve 2022–26 fermée. Les tests synthétiques et chronologiques passent. Deux exécutions donnent les mêmes octets pour les métriques et les prédictions privées. Aucun ordre.

Depuis l'environnement du corpus : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/rankclause_h1.py exotic524/a` ; répéter avec `exotic524/b` et comparer les fichiers.
