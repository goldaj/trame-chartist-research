# Le témoin imite la durée du découpage multi-actifs hors TRAIN

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](METRICS.json). Dans la politique principale, chaque paquet BTC/ETH/PAXG n’est reçu qu’une heure après la clôture. TRAIN janvier–juin 2021, MONITOR juillet–décembre 2021 avec **3 660 paquets admissibles** dans chaque politique. Le seuil de sortie par âge et la graine sont figés avant MONITOR.

| Bras sur MONITOR retardé | Frontières | Dont expirations | Durée moyenne |
|---|---:|---:|---:|
| Retrait de plateforme | 1 173 | 11 | 3,113 h |
| Témoin par âge seul | 1 159 | 7 | 3,157 h |

**+1,43 %** de durée moyenne et **0,0677** de variation totale : le témoin passe les seuils prédéfinis (±10 % et ≤0,10). Ici il constitue un meilleur contrôle qu’un découpage fixe de même moyenne, même si les distributions ne sont pas identiques. Sans délai, les longueurs quasi identiques ne donnent **aucune frontière au même instant UTC** dans cet échantillon : décaler d’une heure une segmentation dont les coupures sont espacées d’au moins deux heures modifie structurellement la comparaison stricte. Ne pas traiter ce zéro comme une preuve d’instabilité de la forme ou comme un score. Pour le pilote, évaluer sur les mêmes cibles, à la vraie origine, sans réaligner a posteriori le futur.

Copier le [lecteur](../20261212_h1_source_erasure_asset_preflight/check.py) près de ce script sous `source_input.py`. Depuis le cache, `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py`. Tests de préfixe et de censure réussis, calcul 0,75 s. Données publiques [Binance](https://github.com/binance/binance-public-data), statistiques dérivées sous CC BY‑NC‑SA 4.0 selon les [conditions](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md). Aucun cours, label ou prévision publié, aucune réserve.