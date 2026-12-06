# D1-67 · COMPRESS

Le token de syntaxe horaire atteint **53,03 %** contre **54,52 %** pour TWIN additif sur les mêmes 1 826 journées Bitstamp, soit **−1,49 point** (IC apparié mensuel 95 % [−2,84 ; −0,22]). Il ne gagne aucune des cinq années face à TWIN. Il ne bat pas non plus de façon établie sa version permutée (+0,17 point) et se situe sous les simples fréquences de signe (−1,23 point).

| Version | Direction équilibrée | Brier |
|---|---:|---:|
| TWIN additif | 54,52 % | 0,247736 |
| Répétitions, entropie conditionnelle, grammaire des signes | 53,03 % | 0,247839 |
| Témoin, permutation des signes dans chaque journée | 52,86 % | 0,247845 |
| Témoin, fréquences sans ordre | 54,26 % | 0,247739 |

Six champs décrivent les suites de signes sur 24 et 72 retours : variété des paires, entropie du prochain signe sachant le précédent et déséquilibre hausse/baisse après les deux derniers signes réobservés dans le passé. Cette syntaxe est calculée entièrement avant la cible. Le test écarte cette représentation et ce décodeur sur ce lot, pas toutes les méthodes de compression. Réserves 2022–26 intactes.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_67_COMPRESS.md) · [Code](../../../research/s3r_d1/compress.py) · [Mesures](metrics.json). Fixtures de monotonie, ordre à histogramme identique, causalité et échelle passées ; deux exécutions égales octet à octet. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.compress --out daily67`.
