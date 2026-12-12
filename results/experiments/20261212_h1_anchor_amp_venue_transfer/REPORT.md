# H1 — La composante « grand mouvement, signe stable » existe sur les deux cotations

3 573 mêmes heures de cinq novembres 2017–21, avec prédictions Bitstamp complètes et censurées inchangées. Les cibles natives spot BTC/USD et BTC/USDT diffèrent **308 fois (8,62 %)**. La chauffe de 20 retours manque pour 74 heures Binance, gardées dans le différentiel avec une cellule amplitude inconnue (−0,115 pp), jamais éliminées.

| Cellule ou total | Bitstamp | Binance |
|---|---:|---:|
| Écart plein–censuré, toutes heures | +2,165 pp | +1,105 pp |
| Petits, signe stable | −0,824 pp [−1,809 ; +0,160] | −0,496 pp [−1,321 ; +0,063] |
| Petits, signe sensible | +1,344 pp [+1,064 ; +1,561] | +0,753 pp [+0,534 ; +1,018] |
| Grands, signe stable | **+1,977 pp [+1,192 ; +3,244]** | **+0,559 pp [+0,051 ; +1,154]** |

IC de cellule sur cinq mois, non corrigés. Le grand/stable passe la règle descriptive préspécifiée et reste positif quand chaque novembre est retiré (+1,366 à +2,237 Bitstamp, +0,280 à +0,771 Binance ; plages de sensibilité, pas des IC). Il représente 91 % du contraste source et 51 % sur Binance en point. La totalité de l’avantage ne passe pas sur Binance via le bootstrap hiérarchique précédent, qui donne [−0,535 ; +2,700]; le contraste par sous-groupe ne change pas cela. Sur Binance, la composante est réduite et la borne basse proche de zéro. Ni périodes distinctes du diagnostic original ni devises identiques, et les catégories utilisent l’issue. Ne pas traiter cela comme une validation indépendante, ni un moyen d’identifier la composante à l’origine.

Reproduire : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python /chemin/check.py` depuis racine d’archives pré-2022, mêmes imports que [transfert de l’ancre](../20261212_h1_anchor_path_binance_transfer/REPORT.md). [Protocole](PROTOCOL.md). Aucun accès réservé.
