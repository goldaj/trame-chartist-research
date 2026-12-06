# D1-59 · BASIS : les écarts entre places donnent un petit gain brut, non confirmé

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/a5931b8a35f53b3343c66cc9c20274bedb219199/research/s3r_d1/PROTOCOL_59_BASIS_D1.md) · [Code](../../../research/s3r_d1/basis.py) · [Mesures](metrics.json).

La cible reste le signe BTC/USD Bitstamp au jour suivant, 1 826 origines 2017–21. Les champs sont des divergences de rendements relatifs entre Bitstamp et Binance Spot, avec une heure de marge avant l'origine. Pas de prix brut USD/USDT comparable et aucune revendication de disponibilité historique certifiée. Tous les bras ajustés ont les mêmes dates d’apprentissage ; pas de masque comme variable, repli TWIN pour 2017 et en cas de donnée manquante. Les effectifs exacts par pli et les 53 empreintes Binance sont dans les mesures.

| Variante | Précision équilibrée (%) | Brier |
|---|---:|---:|
| BASIS | 54,81 | 0,247260 |
| TWIN canonique (tout TRAIN) | 54,52 | 0,247736 |
| TWIN, même TRAIN limité | 54,40 | 0,247000 |
| Retours Bitstamp seuls, même TRAIN limité | 54,10 | 0,247330 |
| Écarts entre places retardés d’un jour, même TRAIN limité | 54,61 | 0,246973 |

BASIS gagne +0,41 point sur le témoin TWIN à TRAIN comparable (IC 95 % apparié [−0,53 ; +1,41], sur quatre années gagnées et le repli 2017), et +0,20 point sur le témoin retardé (IC [−0,91 ; +1,31], trois années gagnées). Aucun des trois critères corrigés n'est franchi. Le Brier est meilleur qu'avec le TWIN canonique, moins bon qu'avec le TWIN à TRAIN limité : ne rien attribuer sans le témoin. Aucune promotion.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.basis --private crossvenue02 --out daily59`. Requiert les données privées Binance XV02 vérifiées. CPU, Python 3.12.16/NumPy 2.3.5, fixtures de signe, retard et trous ; métriques et archive privée reproductibles octet pour octet. Agrégats uniquement. Réserves intactes et aucun ordre.
