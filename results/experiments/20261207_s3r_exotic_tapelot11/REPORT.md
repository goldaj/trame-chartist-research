# H1-328 TAPELOT11 — deux jours MONITOR exacts

[Protocole](../../../research/s3r_exotic/PROTOCOL_328_TAPELOT11.md) · [Outil](../../../research/s3r_exotic/tapelot11_h1_328.py) · [Mesures](metrics.json)

Les 14 novembre et 12 décembre 2019 reproduisent exactement les neuf champs sur 48/48 heures de Binance. Empreintes et continuité vérifiées ; relecture locale identique. Le signe strict des rafales diffère du témoin à tuples intra-minute inversés sur 12/24 puis 7/24 heures. Ce n’est pas une preuve prédictive.

Total : 25 jours sources, 600 heures ; 22 jours du calendrier (16 TRAIN, 6 MONITOR), jusqu’à 368 origines TRAIN et 138 MONITOR avec 1 h de marge. 85,22 MiB de ZIP transférés avec succès. Une nouvelle paire pourrait franchir le seuil par sa borne maximale : audit avant nouvelle paire, sans augmenter les plafonds ni remplacer de dates exclues. Aucun entraînement, aucune réserve ouverte.

Rejouer depuis la racine avec les archives épinglées en cache : `PYTHONPATH="$PWD/deps:$PWD" python -m research.s3r_exotic.tapelot11_h1_328 --out out/h1-328`.

**Erratum de partition (H1-329)** : le protocole et la première version du rapport appelaient ces deux dates « TRAIN ». Selon TAPECALENDAR, elles suivent le 1er octobre et appartiennent à MONITOR. Ni les données, ni les résultats, ni la partition effective ne changent ; il n’y a pas eu de fit.
