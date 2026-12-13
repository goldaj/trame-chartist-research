# Re-franchissements J+1 : compter les lettres suffit ici

Le rang du BTC par rapport aux trois clôtures précédentes change au moins deux fois avant 23:00 dans **1 307 des 1 826 jours (71,6 %)**. Il y a donc assez souvent un ordre à observer. Sur ces cinq plis complets, lui donner une tête distincte ne rend pas les prévisions meilleures.

| Modèle | Précision équilibrée | Brier | Réparées / ajoutées vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | .247736 | — |
| TWIN + histogramme des sauts | 54,571 % | .247732 | 1 / 0 |
| TWIN + histogramme + vraies transitions | 54,224 % | .247722 | 2 / 7 |
| TWIN + histogramme + transitions attendues après mélange | 54,571 % | .247730 | 2 / 1 |

La différence ordre réel moins témoin sans ordre est **−0,347 point**, intervalle exploratoire apparié par mois **[−0,703 ; −0,060] point**. Elle ne s'appuie que sur quelques décisions ; en 2020 et 2021 les quatre méthodes ont la même précision équilibrée. L'histogramme seul ajoute une correction, insuffisante pour retenir un gain. L'ordre a un Brier un peu plus bas, mais la différence minuscule ne compense pas le recul sur la direction. Le test fixe un découpage et un budget, pas une impossibilité de prédire avec des frontières par niveaux. Pour distinguer faible pondération et faible contenu, un suivi indépendant peut confronter les signaux seuls (même pénalité, sans déplacer le seuil) avant de chercher un autre vocabulaire.

[Protocole avant ajustement](./PROTOCOL.md) (`d2729319b045798131af7dcda6c12107e34a8cae)), [code](./check.py), [métriques et empreintes](./metrics.json). TWIN reproduit sur les mêmes cibles, seuils et probabilités ; contrôle minuit et permutation synthétique passent. Rejeu depuis la racine avec inputs Bitstamp pré-2022 et fichier de référence local : `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python results/experiments/20261213_d1_reference_recross_words/check.py`. Aucune réserve ni valeur par origine publiée.
