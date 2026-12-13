# Première sortie : la perte d'ordre se retrouve le 1er novembre

Le calcul préspécifié a relu 1 472 636 transactions et 287 fenêtres (archive Binance au comptant du 1er novembre 2021). Les deux scripts, indépendants sur la mesure de la cause au grain minute, concordent exactement à ancre fixe.

| Seuil | Ambiguë à la minute, ancre fixe, 15 nov. | 1er nov. | 1er nov. en libérant l'ancre |
|---:|---:|---:|---:|
| 1 pb | 116/287 (40,42 %) | 185/287 (64,46 %) | 186 cas |
| 5 pb | 14/270 (5,19 %) | 23/285 (8,07 %) | 24 cas |
| 10 pb | 5/211 (2,37 %) | 5/243 (2,06 %) | 5 cas |
| 20 pb | 1/88 (1,14 %) | 1/115 (0,87 %) | 1 cas |

À 1 pb, le sens de la première sortie est ambigu dans **645 cas pour 1 000** si l’on ne connaît que les extrêmes minute, contre 12/287 avec des paquets d'une seconde et 0/287 à 1 ms (ancre fixe). Hors ordre sur la dernière milliseconde précédente, l’ancre n’a plusieurs valeurs que sur 11/287 fenêtres ; à 1 ms elle crée deux causes ambiguës à 1 pb, une à 5 pb. À 20 pb elle peut même changer l’**existence** de la sortie d’une fenêtre (un cas), ce qui n’était pas arrivé le 15. L'incertitude d’ancre est distincte ; ici son effet est plus faible que l’effacement d’ordre par la minute. Pour une grammaire qui émet sur barrière étroite, prévoir un état inconnu plutôt que fixer arbitrairement l'ordre ; élargir le seuil réduit les cas ambigus mais élimine aussi des sorties. Deux jours de vérification de mesure, sur un seul marché, sans performance prédictive ni estimation de latence de réception. Ne pas choisir un seuil après observation de ces résultats comme si c'était une validation.

[Protocole](./PROTOCOL.md), [agrégats et SHA](./metrics.json), [rejeu](./replay.sh) : `sh replay.sh BTCUSDT-trades-2021-11-01.zip ../20261213_gram_first_exit_real_clock/check.py ../20261213_valid_first_exit_anchor_uncertainty/check.py`. Aucun prix ni série individuelle publiée.
