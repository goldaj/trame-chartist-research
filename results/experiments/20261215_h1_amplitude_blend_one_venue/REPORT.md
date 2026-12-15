# H+1 — La fusion à deux places bat le découpage pair/impair, mais le gain reste minime

| Brier ordonné marginal (plus bas = mieux) | S1 2021 | S2 2021 |
|---|---:|---:|
| Un modèle Bitstamp de 90 jours | 0,182865 | 0,196819 |
| Deux demi-fenêtres Bitstamp de 45 jours | 0,183102 | 0,196726 |
| Deux demi-tables Bitstamp, heures paires et impaires | 0,182882 | 0,196816 |
| Binance seul | 0,182768 | **0,196596** |
| Fusion Bitstamp + Binance | **0,182702** | 0,196634 |

La fusion bat les demi-tables paires/impaires de **0,000180 et 0,000182**, intervalles mensuels entièrement positifs sur les deux lots. Elle ne bat pas de façon établie la coupure de 45 jours au deuxième semestre (écart 0,000092 [−0,000057 ; +0,000221]), ni Binance seul à aucun semestre. **Le simple découpage pair/impair n’explique pas le gain**, mais d’autres façons de lisser ou recalibrer un seul flux ne sont pas exclues. Aucune conclusion sur le sens.

Les deux compteurs de chaque témoin s’additionnent exactement au compteur de 90 jours, y compris les replis. Même horloge, mêmes 4 344 et 4 416 cibles, même contrôle Binance d’origine. Résultat exploratoire sans réserve ni adaptation après score. Rejeu sous verrou H1, un fil : `PYTHONPATH=. python check.py base.py dossier_BTCUSDT`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats et empreintes](metrics.json).
