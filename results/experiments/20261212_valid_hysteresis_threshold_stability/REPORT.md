# Le déclenchement sans horloge imposée reste trop rare et sensible au seuil

[Protocole](PROTOCOL.md) · [Code](check.py). Source Bitstamp BTC/USD, **43 824 heures** descriptives 2017–21. Le seuil D a été calibré avant 2017 sur les écarts entre horizons 1/4/12h, sans direction future. Les comparaisons sont synchrones ; seule la mémoire peut créer un cycle.

| Seuil | Coupures | Jaccard exact vs D | Coupures du seuil D retrouvées à ±1 h |
|---|---:|---:|---:|
| 0,8 × D | 205 | 16,47 % | 32,46 % |
| D | 191 | 100 % | 100 % |
| 1,2 × D | 187 | 29,45 % | 47,12 % |

**191 heures (0,44 %)** ne satisfont pas le seuil de couverture de 1 %. Aucun des deux témoins n’atteint 50 % de stabilité. On écarte ce réglage avant d’entraîner un modèle ; le résultat n’exclut pas les comparaisons de sources dont les heures de mise à jour diffèrent réellement. Les ablations sans mémoire et sans marge (égalité non informative) ont donné zéro frontière. Préfixes comparés aux trois seuils, aucune donnée future requise pour le découpage. Le rapprochement ±1 h est un diagnostic rétrospectif uniquement.

`PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py` depuis le cache BTC. Exécution 1,11 s. Aucune direction ni réserve lue, aucun cours publié.