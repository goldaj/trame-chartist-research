# Choix causal d'un donneur entre actifs J+1

Protocole avant fit, 16 SHA, deux replays identiques, 184 préfixes et 256 mots exhaustifs. BTC/ETH/XRP/LTC, 148 origines TRAIN chacun, 184 non utilisées pour fit ; 2019 (365) et 2020/21 (731) par actif. Décodeurs figés. La sélection examine les 90 labels déjà réalisés de la cible (BEST/WORST) ou la distribution non étiquetée des 90 mots (NEAR), puis le prochain signe. POOL et EXPOOL ont des effectifs respectivement 4 et 3 fois supérieurs à NATIVE ; aucun effet attribué à la diversité seule. Les six variantes LAST sont exactement identiques à NATIVE sur chaque actif, fenêtre et origine.

| Bras | BTC 2019 | BTC 20/21 | ETH 2019 | ETH 20/21 | XRP 2019 | XRP 20/21 | LTC 2019 | LTC 20/21 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST-NATIVE | 51.005 | 57.362 | 56.510 | 55.271 | 58.100 | 56.684 | 53.709 | 53.245 |
| COUNT-NATIVE | 45.337 | 52.943 | 51.904 | 51.169 | 53.899 | 51.982 | 54.032 | 55.104 |
| LAST-POOL | 51.005 | 57.362 | 56.510 | 55.271 | 58.100 | 56.684 | 53.709 | 53.245 |
| COUNT-POOL | 47.367 | 55.636 | 53.765 | 56.129 | 54.940 | 53.247 | 52.237 | 52.371 |
| LAST-EXPOOL | 51.005 | 57.362 | 56.510 | 55.271 | 58.100 | 56.684 | 53.709 | 53.245 |
| COUNT-EXPOOL | 50.723 | 57.313 | 53.765 | 56.129 | 56.425 | 53.931 | 50.833 | 49.850 |
| LAST-BEST | 51.005 | 57.362 | 56.510 | 55.271 | 58.100 | 56.684 | 53.709 | 53.245 |
| COUNT-BEST | 51.007 | 56.617 | 52.621 | 53.267 | 57.376 | 54.328 | 49.887 | 49.218 |
| LAST-WORST | 51.005 | 57.362 | 56.510 | 55.271 | 58.100 | 56.684 | 53.709 | 53.245 |
| COUNT-WORST | 49.543 | 51.766 | 49.348 | 54.068 | 49.042 | 50.242 | 54.047 | 49.644 |
| LAST-NEAR | 51.005 | 57.362 | 56.510 | 55.271 | 58.100 | 56.684 | 53.709 | 53.245 |
| COUNT-NEAR | 52.370 | 54.717 | 48.094 | 54.650 | 56.780 | 54.797 | 51.577 | 50.764 |

**BTC 2020–21.** COUNT-BEST 56,617 % vs LAST 57,362 %, 76 réparations, 79 dommages, borne −3,463 pp ; change de donneur 37 fois. Il bat WORST 51,766 % (borne +0,842 pp) mais ne bat pas le COUNT-NATIVE avec borne positive (−0,614 pp), ni les autres contrôles. COUNT-EXPOOL 57,313 % vs LAST 57,362 % (4 bascules : 2 réparations et 2 dommages, borne−0,354 pp). Sa quasi-égalité révèle une redondance du décodeur, et non une meilleure prédiction. COUNT-POOL 55,636 %, borne +0,479 vs COUNT-NATIVE mais −4,650 vs LAST. 2019 BEST 51,007 vs LAST51,005, borne−4,144 ; NEAR52,370 également non robuste.

ETH POOL/EXPOOL 56,129 contre LAST55,271 en 2020/21 (borne−1,840), 2019 au-dessous. XRP BEST57,376 en 2019 contre58,100 ; 54,328 en 2020/21 contre56,684, et le pire témoin seul est dépassé. LTC COUNT-NATIVE55,104 vs LAST53,245 (borne−0,024 pp), dépasse plusieurs donneurs ; BEST49,218 récent. Aucune promotion. La sélection du passé peut battre un donneur volontairement mauvais, mais aucune preuve de gain de direction contre les références sur les deux fenêtres. Pareil score n'est pas forcément mêmes décisions : BTC EXPOOL 4 cas différents, LAST 0. Réserve fermée.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json)
