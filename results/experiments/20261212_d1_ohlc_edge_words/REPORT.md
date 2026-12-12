# D1 : les mots de bords OHLC à la minute n’améliorent pas la direction

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures agrégées](metrics.json). Précontrôle D1 UTC réussi. Binance spot BTCUSDT, archives mensuelles avec sommes SHA-256 ; TWIN / cible BTCUSD Bitstamp, support pré-2022. La série 2017–21 fournit 30/29/30/29/30 origines sur 30 par novembre, après fenêtres complètes. TRAIN successifs 59, 89 et 118 origines ; MONITOR 30, 29 et 30.

| Bras | Précision équilibrée sur les 89 jours | Brier | Corrections / nouvelles erreurs | Avec repli TWIN, 1 826 jours |
|---|---:|---:|---:|---:|
| TWIN | 55.076 % | 0.251636 | 0 / 0 | 54.521 % |
| mask | 53.005 % | 0.250972 | 6 / 8 | 54.470 % |
| positions | 54.116 % | 0.251602 | 6 / 7 | 54.520 % |
| words | 50.783 % | 0.250971 | 6 / 10 | 54.368 % |
| lag | 56.338 % | 0.250538 | 7 / 6 | 54.622 % |

**Conclusion.** Les mots (50,783 %) reculent face au masque (53,005 %) et aux positions (54,116 %), et plus encore face aux mots retardés (56,338 %). Aucun avantage robuste : les mots perdent en 2019 et 2020 et font égalité en 2021 face à TWIN. Les probabilités peuvent légèrement mieux scorer sans améliorer les décisions au seuil gelé. Sur la campagne entière, même si on corrigeait parfaitement les 40 erreurs de TWIN sur les jours couverts, le plafond serait 56,716 %. Ce plafond dépend de la couverture, pas d’une limite générale des bougies minute.

Rejeu sur données locales qualifiées : depuis la racine d’exécution, `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py`. SHA-256 du code exécuté : `31d8058f51db8e33a9971308449494e6b86f2e7619913ddfd5d9b3d49a852836`. Le helper `score` horaire hérité n’est pas appelé : aucune borne d’incertitude n’est rapportée pour ces trois mois. Ne pas traiter les bords comme des comptes de premiers contacts H/L ni ces OHLC d’une place comme preuve de trajectoire complète. Réserve fermée.
