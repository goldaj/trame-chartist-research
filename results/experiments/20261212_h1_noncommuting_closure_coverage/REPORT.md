# Boucles de prix et d’activité : le résidu sans aire est trop rare

[Protocole gelé](PROTOCOL.md) · [Code](check.py). BTC/USD Bitstamp, H1 2017–2021. Contrôle de préfixe réussi après modification arbitraire des volumes futurs ; aucun ajustement ni label de direction utilisé.

| Année | Heures UTC | Fermetures | Expirations | Réinitialisations | Aire nulle, résidu non nul |
|---|---:|---:|---:|---:|---:|
| 2017 | 8 760 | 439 | 341 | 0 | 2 |
| 2018 | 8 760 | 384 | 362 | 0 | 5 |
| 2019 | 8 760 | 400 | 345 | 0 | 3 |
| 2020 | 8 784 | 430 | 347 | 29 | 4 |
| 2021 | 8 760 | 397 | 345 | 0 | 4 |

**18 fermetures sur 2 050 (0,88 %)** ont une aire nulle et un résidu non nul. Aucune année n’atteint les 20 cas prévus par le protocole : ne pas ajuster de modèle sur ce seul résidu. Avec toutes les aires, la pile modifie la représentation de **44 des 153** classes du témoin de même durée, histogramme et aire (42 classes couvrent plusieurs années). Au total, **260 des 2 050** fermetures appartiennent à ces classes ambiguës (12,68 %). C'est une différence de représentation, pas une amélioration de prévision. Les fermetures ne représentent que 4,68 % des 43 824 heures du corpus descriptif : pour un éventuel test de direction, préciser la durée de disponibilité du dernier fragment plutôt que changer la cible ou exclure les autres heures.

Depuis le répertoire des historiques, `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py` (0,83 s avec le cache). Empreinte SHA‑256 des clôtures UTC puis des cinq colonnes OHLCV lues avant 2022, représentées en little-endian : `bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3`. Aucun prix publié ni accès à la réserve.