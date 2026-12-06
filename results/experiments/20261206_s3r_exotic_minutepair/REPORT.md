# H1-140 · MINUTEPAIR
**Pas d’amélioration.** Sur les 1 778 heures (4,06 %) réellement modifiables, ajouter les écarts de rendements minute Binance–Bitstamp fait passer CUT de **56,24 % à 55,94 %** de précision équilibrée (−0,29 point ; IC apparié 95 % [−0,83 ; +0,19] ; borne unilatérale corrigée −0,89). Sur les 43 800 origines, sans abstention et avec repli CUT ailleurs, 55,70 % contre 55,71 %. Aucun gain annuel strict contre CUT.
 
| Variante | Sur les heures modifiables | Brier (plus bas = mieux) |
| --- | ---: | ---: |
| CUT gelé | 56,24 % | 0,246077 |
| Écarts 5/15/30 min, arrêt à −2 min | 55,94 % | 0,246011 |
| Témoin Bitstamp seul | 55,83 % | 0,245810 |
| Témoin écart décalé de 10 min | 55,73 % | 0,246011 |

La variante fait descriptivement mieux que les deux régressions témoins (+0,12 et +0,22 point), mais pas mieux que ne rien ajouter, et aucune différence positive n’est établie. Les cinq mois de novembre 2017–21 donnent 2 632 origines appariées avec 41 clôtures successives valides ; une correction n'était autorisée qu'avec 600 exemples passés compatibles. Pas de prix agrégé entre USD et USDT, pas de cibles modifiées, pas de réserve 2022–26 lue. Dates communes, pas un deuxième échantillon de validation. Ces résultats ne justifient pas de télécharger largement d’autres minutes pour cette variante ; ils ne tranchent pas la question d'autres signaux inter-places.

[Protocole préalable](../../../research/s3r_exotic/PROTOCOL_140_MINUTEPAIR.md) `8405262fbcdc84d3f88b85d6419692ba1ea87789`. [Programme](../../../research/s3r_exotic/minutepair.py) et [métriques](metrics.json), avec hashes d'archives. Test de future altérée et rejet d'une minute manquante passés ; double exécution et comparaison des agrégats et prédictions privées octet à octet passées. Commande `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.minutepair --out exotic140`, Python 3.12.16 / NumPy 2.3.5. Le 55,71 % est toujours un repère exploratoire, pas la confirmation de 60 %.
