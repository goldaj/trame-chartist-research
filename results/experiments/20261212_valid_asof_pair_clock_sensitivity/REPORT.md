# Déplacer l’horloge change la majorité des coupures

[Protocole](PROTOCOL.md) · [Code](check.py). BTC/USD Bitstamp, **43 824 heures avant 2022**. La grammaire des cycles de comparaison coupe souvent avec des horloges artificielles différentes, mais pas aux mêmes moments. Aucun cycle sur les comparaisons synchrones ; tests de préfixe réussis.

| Ordre | Coupures | Jaccard exact vs ABC | Coupures ABC à ±1 h |
|---|---:|---:|---:|
| ABC | 5 069 | 100 % | 100 % |
| ACB | 3 755 | 7,22 % | 35,39 % |
| BAC | 3 747 | 6,40 % | 35,92 % |
| BCA | 5 068 | 9,62 % | 42,55 % |
| CAB | 4 989 | 9,05 % | 41,45 % |
| CBA | 3 826 | 1,90 % | 28,68 % |

Même **BCA**, qui ne diffère que d’une coupure au total, ne recouvre que **42,55 %** des moments ABC à une heure près. Les cinq témoins sont sous le seuil de 50 % fixé avant exécution : écarter ce découpage cyclique artificiel sans lui consacrer un modèle. Cela ne réfute pas les comparaisons entre des événements dont les délais observés font partie du signal.

`PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py` depuis le cache BTC. Empreinte de lecture épinglée, 0,81 s, aucun label, aucun prix publié, aucune réserve ouverte.