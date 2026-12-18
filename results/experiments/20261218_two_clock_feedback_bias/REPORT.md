# BTC : correction lente des erreurs après clôture, H+1 et J+1

**Aucun gain.** Après l'échec des analogues à J+1, on enlève complètement la recherche de voisins : seule la moyenne exponentielle des erreurs signées du score gelé est ajoutée au modèle. Correction et témoins n'utilisent que les cibles closes avant la décision suivante.

| Horizon | Sans correction | En ligne 28 j | En ligne 91 j | Gelé 91 j | Retard 7 j / 91 j |
|---|---:|---:|---:|---:|---:|
| H+1, 17 520 h | 55,308 % | 55,202 % | 55,113 % | 55,256 % | 55,154 % |
| J+1, 731 jours | 56,317 % | 50,690 % | 53,071 % | 53,504 % | 52,645 % |

H+1 à 28 j : 308 corrections et 317 erreurs ajoutées, −0,106 point, IC 95 % par jours [−0,393 ; +0,183]. J+1 à 91 j : 71 corrections et 82 erreurs ajoutées, −3,246 points, IC 95 % par semaines [−6,144 ; −0,152]. Aucune variante ne bat son modèle intact sur l'ensemble MONITOR.

La correction vise le score transformé par sigmoïde autour du seuil équilibré, pas une probabilité démontrée bien calibrée. Ce résultat exclut une règle précise, pas toute forme de recalibrage ou d'ajustement à un changement de régime. [Protocole](PROTOCOL.md), [code](run.py), [métriques](metrics.json), mêmes découpes 2017–2019 puis 2020/21 ; réserve 2022–2026 intacte.
