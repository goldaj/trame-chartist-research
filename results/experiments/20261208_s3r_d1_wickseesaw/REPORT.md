# D1-460 WICKSEESAW — résultat exploratoire

54,258 % contre 53,936 % en rotation, 54,554 % avec les marges seules et 54,521 % TWIN. La liaison change le mot dans 1 604 / 1 706 fenêtres et 79 décisions face à la rotation. Face à TWIN : −0,263 point, IC95 [−1,437 ; +0,902]. Le quatrième champ est exactement la différence des deux premiers : aucun élément récupérable supplémentaire. Brier 0,247639 contre 0,247736 TWIN, sans confirmation. Le résultat ne retient pas le mécanisme.

[Protocole préalable](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/wickseesaw_d1.py). Bitstamp BTC/USD, même cible/référence et repli là où le pli TRAIN ne permet pas l'ajustement. Une seule source et période exploratoire pré-2022, aucune validation indépendante. Réserve 2022–26 fermée.

Rejouer depuis la racine du dossier de travail avec les entrées épinglées du laboratoire : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/wickseesaw_d1.py daily460/a`. Deux exécutions comparées octet par octet ; collision synthétique et test anti-fuite intégrés. SHA-256 de l'archive privée non publiée : `e54414ce632b14e71f833c0b43797eec7adf857188f088c6c759cfb261c3ca34`.
