# Première comparaison SOMA H+1 : pas de gain

[Protocole gelé](PROTOCOL.md) · [Code](check.py). Données officielles et dix empreintes des audits [WORLD](../20261212_world_nyfed_auction_clock/REPORT.md), [H1 hiver](../20261212_h1_nyfed_winter_clock_transfer/REPORT.md) et [H1 historique](../20261212_h1_soma_historical_transfer/REPORT.md). `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python check.py <dix fichiers JSON>` depuis la racine, archive Bitstamp locale épinglée. Python/NumPy/SciPy CPU, sans aléa. TRAIN 160 heures sur 20 annonces, MONITOR 144 heures sur 18 annonces (5 semaines échantillonnées). Chaque bras partage les mêmes origines horaires BTC et le même seuil par cas. « Retardé » signifie dernière enchère admissible mesurée dans les quatre jours civils précédents, pas la dernière enchère sur le marché entier.

| Bras | Précision équilibrée | Brier | Corrections / nouvelles erreurs vs CUT |
|---|---:|---:|---:|
| CUT | 53,175 % | 0,25151 | 0 / 0 |
| Horloge seule | 49,735 % | 0,25454 | 19 / 20 |
| Taux moyen | 48,501 % | 0,25487 | 18 / 21 |
| Quantité non servie | 49,118 % | 0,25486 | 19 / 21 |
| Taux + quantité + attribution | 48,589 % | 0,25525 | 20 / 22 |
| Même contenu retardé | 51,411 % | 0,25590 | 23 / 21 |

Le modèle complet est sous CUT **et** sous le témoin horaire. Écart au CUT de **−6,52 à −2,11 points** quand on retire à tour de rôle chacune des cinq semaines MONITOR (sans réentraînement). Le retardé répare plus de décisions qu'il n'en dégrade, mais la précision équilibrée baisse car les classes n'ont pas la même taille. Aucun gain sur Brier. L'échantillon est petit, ses heures ne sont pas indépendantes et les semaines de qualification ne constituent pas une confirmation. Ne pas retoucher les seuils sur ce lot. Ce bras n'est pas promu ; l'archive entière ou une autre mesure de stress ne sont pas réfutées. Aucun prix ni prévision par cas publiée ; réserve 2022–26 intacte.
