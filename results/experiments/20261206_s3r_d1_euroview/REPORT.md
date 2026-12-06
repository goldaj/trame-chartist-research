# D1-73 · EUROVIEW

**Le BTC coté en euros sur Bitstamp ajoute une vue différente, pas un gain fiable.** Sur 1 826 clôtures, incorporer les écarts EUR–USD donne **54,53 % contre 54,52 %** pour TWIN (écart +0,008 point ; IC apparié mensuel 95 % [−1,11 ; +1,13]). Sur les 1 461 jours où une correction est effectivement possible, le candidat fait 54,00 % contre 54,01 %. Le Brier ponctuel global descend de 0,247736 à 0,247672, sans intervalle comparatif estimé pour cet écart.

| Variante | Sur 1 826 origines | Sur jours ajustables |
|---|---:|---:|
| TWIN seul | 54,52 % | 54,01 % |
| EUROVIEW | 54,53 % | 54,00 % |
| Écart des devises retardé d'un jour | 54,61 % | 54,11 % |
| Bitstamp USD comparé à lui-même retardé | 52,33 % | 51,35 % |

Les directions EUR et USD coïncident sur **1 733/1 826 (94,91 %)** des mêmes journées, sans constituer un nouvel échantillon de validation. Les 1 826 dates possèdent l'historique nécessaire ; 365 sont en repli faute de 90 résidus hors échantillon antérieurs suffisants. La comparaison emploie les rendements de deux marchés distincts sur la même plateforme, pas la division de niveaux bruts et pas un taux de change pur. Aucun signal au-delà du modèle USD seul établi.

[API officielle OHLC Bitstamp](https://www.bitstamp.net/api/) : six captures datées 2016–21, **275 634 octets**, 2 081 bougies valides, six rejets dans la capture 2016 et aucune imputation. Valeurs originales conservées hors dépôt ; requêtes et empreintes des captures dans [les métriques](metrics.json). [Protocole préalable](../../../research/s3r_d1/PROTOCOL_73_EUROVIEW.md) · [Code](../../../research/s3r_d1/euroview.py). Fixtures d'échelle, temps et dates manquantes passées et deux exécutions identiques sur les captures épinglées. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.euroview --private euroview_sources --out daily73` (ajouter `--fetch` uniquement pour constituer les captures). Réserves intactes.
