# BTC et or tokenisé : les frontières changent lorsque l’or a un jour de retard

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats et empreintes](METRICS.json). **8 700 / 8 760 origines horaires** communes BTC/USD Bitstamp, PAXG/USDT spot Binance et PAXG retardé. Une heure de marge avant l’origine pour chacun des deux flux, aucun comblement des trous et aucune cible lue.

| Lecture | Clôtures | Espacement moyen, sans traverser les trous | Jaccard vs retards fixes |
|---|---:|---:|---:|
| Retards fixes 0 et 1 | 1 318 | 6,57 h | — |
| Retard mobile à chaque pas | 855 | 10,08 h | 20,06 % |
| Retards fixes, sources inversées | 1 282 | 6,75 h | 24,40 % |
| Retards fixes, or retardé de 24 h | 1 429 | 6,06 h | 8,49 % |

Dans la lecture principale, le retard 1 est éliminé seul en premier dans **56,15 %** des clôtures, contre **44,65 %** avec l’or retardé. Changer les données change les frontières ; cela ne prouve ni que BTC mène l’or, ni qu’elles aident CUT. Les cadences et les distributions de lettres aussi changent. Le contraste le plus proche en cadence est l’inversion des rôles, mais cela ne remplace pas un témoin de même durée et de mêmes lettres, choisi sur TRAIN.

Pour le rejeu, copier le [parseur](../20261212_gram_lag_exhaustion_boundary/check.py) près du script comme `parent.py`, et le [lecteur](../20261212_h1_source_erasure_asset_preflight/check.py) comme `packet_input.py`. Depuis le cache, `PYTHONPATH=. OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python chemin/check.py DOSSIER_PAXG`. Égalité des préfixes et reset au trou vérifiés. [Binance Vision, conditions de données](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md), agrégats de recherche non commerciale, CC BY-NC-SA 4.0. Ce n’est ni l’or physique, ni le marché Hyperliquid. Aucun prix/cas publié, aucune réserve ouverte.
