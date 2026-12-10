# D1-925 · RARETÉ PAR ÉPISODES

La rareté par épisodes donne 299 coupes, contre 521 pour les heures. Il reste 264 origines avec une coupe pour les deux, dont 30 réellement déplacées. Tous les bras prédisent sur les 1 826 dates, sans abstention.

| Bras | Coupes / 1 826 | Précision équilibrée TRAIN long | TRAIN court |
|---|---:|---:|---:|
| TWIN | — | 54,521 % | 54,521 % |
| Épisodes | 299 | 53,613 % | 52,757 % |
| Heures | 521 | 53,317 % | 52,909 % |
| Épisodes, masque commun | 264 | 54,046 % | 53,036 % |
| Heures, masque commun | 264 | 53,986 % | 53,036 % |
| Durée sur la coupe épisodes | 299 | 53,715 % | 52,960 % |
| Marginales | 0 | 54,130 % | 53,553 % |

Écart épisodes–TWIN −0,907 point (IC95 % par mois [−2,238 ; +0,365]). Le petit avantage sous le TRAIN long au masque commun disparaît sous le court. Pas de nouvelle grammaire canonique. Le premier lancement s’est arrêté avant ajustement sur un import manquant du précontrôle UTC ; l’import a été ajouté et versionné avant les deux exécutions réussies, sans changer l’hypothèse ni les seuils.

[Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/4c054ec3327f16100fee107e52c094b7baa095f1), contrôle UTC sur trois dates et double rejeu à l’identique. Rejouer : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/episodic_d1_925.py /tmp/trame-d925`. Aucun prix ou cas publié, aucune réserve.
