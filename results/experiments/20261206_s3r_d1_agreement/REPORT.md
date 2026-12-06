# D1-66 · AGREEMENT
L’accord des signes horaires entre Binance et Bitstamp ne bat pas TWIN pour prévoir le sens du jour suivant : **54,38 % contre 54,52 %** (−0,14 point ; IC apparié mensuel 95 % [−1,14 ; +0,86] ; borne unilatérale corrigée −1,24 point). Un seul pli annuel gagne contre TWIN. La calibration de probabilité (Brier) se dégrade légèrement.

| Version | 1 826 jours officiels | 1 403 jours ajustables | Brier officiel (plus bas = mieux) |
| --- | ---: | ---: | ---: |
| TWIN gelé | 54,52 % | 54,27 % | 0,247736 |
| Signes inter-places contemporains jusqu’à −1h | 54,38 % | 54,05 % | 0,247762 |
| Bitstamp comparé à lui-même une heure avant | 54,40 % | 54,10 % | 0,247749 |
| Signes inter-places de la veille | 53,03 % | 52,40 % | 0,247726 |

AGREEMENT fait mieux que le témoin de la veille (+1,35 point) sur l’ensemble mais pas mieux que les deux autres références. Ce test ne démontre ni l’inutilité des données inter-places ni une capacité à dépasser la référence. 1 531 jours avaient les deux chemins complets ; 1 403 permettaient de calibrer sur au moins 90 jours éligibles plus anciens. Repli strict identique aux prédictions TWIN pour les autres ; cible, seuil, coupures, embargo 20 jours et univers inchangés. Aucun accès aux années réservées. Les mesures d’accord ne comparent pas directement les niveaux USD et USDT.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_66_AGREEMENT.md) · [Code](../../../research/s3r_d1/agreement.py) · [Agrégats et empreintes](metrics.json). La première fixture a rejeté un désalignement de longueur dans le témoin décalé, corrigé en tronquant aux 24 retours prévus avant lecture des données réelles. Fixtures de causalité, d’échelle et de rupture passées ; deux réexécutions égales octet à octet. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.agreement --private crossvenue02 --out daily66`.
