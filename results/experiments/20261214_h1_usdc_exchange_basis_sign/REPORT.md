# H1 : le numéraire USDC change plus souvent l’écart entre places que la direction de BTC

8 740 des 8 760 heures cibles ont les trois archives alignées. La correction USDC fait basculer le signe de BTC sur **53 heures (0,61 %)**, mais celui de l’écart Binance–Bitstamp sur **761 (8,71 %)** ; 11 heures en commun. Sur les 53 inversions de direction, le vote Binance brut contredit Bitstamp 23 fois et celui ajusté 30 : la conversion n’est pas automatiquement un meilleur alignement spot.

| Déclenchement et lecture | BA sur les mêmes cibles | Réparations / dommages |
|---|---:|---:|
| CUT seul | **53,807 %** | 0 / 0 |
| A · direction BTC brute sur 53 inversions | 53,808 % | 15 / 15 |
| A · direction BTC/USDC sur 53 inversions | 53,797 % | 11 / 12 |
| B · signe de l’écart brut Binance–Bitstamp | 53,477 % | 167 / 196 |
| B · signe de l’écart ajusté par USDC | 53,627 % | 191 / 207 |
| B · direction Bitstamp sur les mêmes 761 heures | 53,202 % | 203 / 256 |

Le signe ajusté de l’écart améliore le témoin d’écart brut de **0,150 point**, mais reste sous CUT et ne représente pas une prévision intrinsèque de hausse/baisse du BTC. Son plafond global s’il ne gardait que les corrections connues après coup est **56,151 %**. USDC n'est pas assimilé à USD ; variation de numéraire, base inter-places et direction de l'actif sont des variables distinctes.

Les 24 ZIP officiels Binance et leurs empreintes sont dans [metrics.json](metrics.json), archive minute Bitstamp et référence épinglées dans le [code](replay.py). Les heures se terminent une heure avant l’origine ; aucune interpolation. Rejeu `python replay.py ARCHIVE_BITSTAMP CUT.npz ARCHIVES_BTC ARCHIVES_USDC`. Ni fit ni ajustement sur la réserve.
