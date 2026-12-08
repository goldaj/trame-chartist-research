# H1-544 ATTENUATE — résultat exploratoire

55,728 % contre 55,733 % en rotation, 55,760 % avec les marges seules et 55,714 % CUT. L'appariement change le mot dans 43 024 / 43 056 fenêtres ajustables et 242 décisions par rapport à la rotation. Face à CUT : +0,014 point, IC95 [−0,077 ; +0,103]. Brier 0,245607 contre 0,245642 CUT, sans confirmation. Le résultat ne retient pas le mécanisme.

[Protocole préalable](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/attenuate_h1.py). Bitstamp BTC/USD, même cible/référence et repli là où le pli TRAIN ne permet pas l'ajustement. Une seule source et période exploratoire pré-2022, aucune validation indépendante. Réserve 2022–26 fermée.

Rejouer depuis la racine du dossier de travail avec les entrées épinglées du laboratoire : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/attenuate_h1.py exotic544/a`. Deux exécutions comparées octet par octet ; collision synthétique et test anti-fuite intégrés. SHA-256 de l'archive privée non publiée : `0d585aaa0e649ca9c5bd09afde994aa030bf65ec62095e553df600c338469cf5`.
