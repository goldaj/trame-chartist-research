# Cycle 48 · WICK : ce que les clôtures minute ne montrent pas

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/91957b0927955523e2d8b9e8493ec0cb40457fd5/research/s3r_exotic/PROTOCOL_48_WICK.md). BTC/USD Bitstamp H1, 43 800 origines sur cinq plis 2017–21 ; embargo de 20 h. Mèches supérieures et inférieures des bougies M1 déjà clôturées, proportions, pression proche du terme et relation au corps, sur 5/10/20 minutes. Le témoin à pseudo-mèches ne connaît pas les extrêmes intraminute ; le témoin roulé connaît les vrais extrêmes mais décale leur position. Les 43 800 cas scorés passent le raccord OHLC. Les colonnes OHLC proviennent des mêmes fichiers M1 vérifiés, pas d'un corpus additionnel.

| Année | Ancre | PIVOT | WICK seul | PIVOT + WICK | Pseudo-mèches | Mèches roulées |
|---|---:|---:|---:|---:|---:|---:|
| 2017 | 53,46 % | 53,46 % | 53,65 % | 53,71 % | 53,60 % | 53,62 % |
| 2018 | 56,66 % | 57,23 % | 56,98 % | 57,31 % | 57,27 % | 57,30 % |
| 2019 | 55,60 % | 57,19 % | 55,60 % | 57,21 % | 57,27 % | 57,09 % |
| 2020 | 56,00 % | 56,58 % | 55,69 % | 56,62 % | 56,56 % | 56,63 % |
| 2021 | 53,63 % | 53,55 % | 53,68 % | 53,64 % | 53,64 % | 53,42 % |
| Regroupé | 55,01 % | 55,54 % | 55,06 % | 55,64 % | 55,60 % | 55,55 % |

**Piste, pas de gain attribué aux vraies mèches.** WICK améliore PIVOT chaque année, mais à l'échelle regroupée de seulement +0,10 pp (IC95 apparié [−0,004 ; +0,21]). Face au témoin roulé, +0,09 pp (IC [+0,02 ; +0,16] ; borne corrigée +0,012 pp) et quatre années sur cinq positives. Face aux pseudo-mèches, +0,04 pp (IC [−0,07 ; +0,15]), non distinguable. Les critères simultanés ne passent pas. Aucun seuil de 60 % atteint ou confirmé.

Contrôles : orientation des mèches, rotation de leurs marges, pseudo-mèche analytique, OHLC invalide, prix futur, parité avec SHOAL, deux exécutions identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. Commande : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.wick --out exotic48`. [Provenance et métriques](metrics.json), données par cas hors Git, aucune réserve ouverte.

**Suite :** tester la position temporelle du dernier plus haut et du dernier plus bas sur plusieurs fenêtres. La chronologie n'est connue qu'entre bougies M1 distinctes, pas à l'intérieur d'une même minute. Conserver un témoin qui ne voit que les extrêmes des ouvertures/clôtures, et un témoin qui supprime le placement temporel à prix identiques.
