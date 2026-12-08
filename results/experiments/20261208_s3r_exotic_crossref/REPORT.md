# H1-525 CROSSREF

Le premier retour dans une plage précédemment quittée clôt une clause. Sur 43 056 fenêtres ajustées, 32 327 (75,08 %) clôturent et 10 312 (23,95 %) atteignent plusieurs plages à la frontière. Les priorités ancienne/récente changent alors l'identité du renvoi, sans changer l'heure de clôture ; la priorité de proximité change 5 682 renvois vs FIFO. Ajouter l'âge et le sens change 515 décisions sur 43 800 origines vs frontière seule.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| FIFO | 55,592 % | 0,245569 |
| Plus récent à frontière identique | 55,594 % | 0,245563 |
| Centre normalisé le plus proche | 55,612 % | 0,245560 |
| Frontière seule | 55,595 % | 0,245573 |
| Marges seules | 55,616 % | 0,245562 |
| CUT | 55,714 % | 0,245642 |

Écart FIFO−CUT −0,122 point, IC95 apparié par mois [−0,287 ; +0,043]. FIFO−frontière −0,003 [−0,105 ; +0,105]. Ni le retour ni son identification n'apportent de gain établi. Les retours qui frappent plusieurs plages sont fréquents, mais le mécanisme de désambiguïsation ne les rend pas plus prédictifs ici.

[Protocole avant examen](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/crossref_h1.py). Bitstamp 2017–21 ; plis mensuels, seuil et repli CUT conservés, réserve 2022–26 fermée. Fixtures vérifiées. Deux exécutions donnent les mêmes octets pour les métriques et les prédictions privées. Aucun ordre.

Depuis la racine du corpus : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/crossref_h1.py exotic525/a` ; répéter avec `exotic525/b` et comparer les fichiers.
