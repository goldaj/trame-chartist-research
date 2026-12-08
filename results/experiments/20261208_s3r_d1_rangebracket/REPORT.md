# D1-424 RANGEBRACKET
Une clause reste ouverte tant que toutes ses plages horaires partagent un même niveau. Une plage sans intersection clôt la clause et ouvre la suivante ; aucune durée future du fragment courant. [Protocole](PROTOCOL.md) gelé avant calcul (`1b11d5d`). 1 826 origines, 1 706 ajustables, garde de deux heures.

| Lecture | Exactitude équilibrée | Brier |
|---|---:|---:|
| Intersection chronologique | 53,521 % | 0,247760 |
| Blocs de quatre heures | 53,309 % | 0,247741 |
| Intersection après permutation | 54,029 % | 0,247679 |
| Marges seules | 54,029 % | 0,247700 |
| TWIN | 54,521 % | 0,247736 |

La permutation déplace les frontières sur 1 691 des 1 706 origines ajustables (99,12 %) ; elle double presque le nombre moyen de fermetures (5,30 contre 2,69 ; le témoin fixe en a 3). La permutation n'est donc pas un témoin strictement apparié en durée, et le découpage fixe ne conserve pas exactement la distribution des durées. Écart face à TWIN −1,000 point, IC apparié mensuel 95 % [−2,190 ; +0,134]. Aucun gain établi, objectif 70 % non atteint, réserve hors essai.

[Code](../../../research/token_grammar/rangebracket_d1.py) et [agrégats](metrics.json). Fixtures : intersection sans inclusion, contact d'un point, permutation et mutation future. Deux exécutions CPU, fichiers de résultats et prévisions locales identiques octet pour octet ; aucun prix ni prévision par origine publié.
```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.rangebracket_d1 daily424/a
```
