# Veto sur désaccord du feedback retardé : aucun gain transporté

Protocole avant score `f5fb671bded533f37501989b80949a53ce797bee`. Transfert strict du lot world_peer_online_balance_robustness : 160/160 BA et 8/8 plafonds parent reproduits exactement, 64 nouveaux scores. 16/16 SHA, 3 329 fixtures, 184 préfixes, deux replays de 10,517/9,332 s identiques SHA-256 `56fe8c40d8ef13bdaeb1bc1759aecd4f00f44021278a6ee19dc2ab563c9f3e28`. Bascules causales : un veto ne peut ajouter une bascule nominale (sauf UNION explicitement opposé) ; le désaccord de la veille ne regarde pas les labels futurs. Budgets réels non forcés a posteriori.

| Actif / fenêtre | LAST | Nominal | Veto 1 | Veto 7 | Veto 30 | Classe7 | Intersection | Majorité | Union | Veto retardé |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51.005 | 51.022 | 51.022 | 51.055 | 50.739 | 51.022 | 50.756 | 51.288 | 50.457 | 50.473 |
| BTC 2020–21 | 57.362 | 58.891 | 58.765 | 58.765 | 58.790 | 58.891 | 58.790 | 58.765 | 58.542 | 58.891 |
| ETH 2019 | 56.510 | 55.031 | 55.031 | 55.354 | 55.658 | 55.315 | 55.942 | 55.031 | 54.972 | 55.031 |
| ETH 2020–21 | 55.271 | 56.404 | 56.279 | 56.127 | 56.127 | 56.404 | 56.127 | 56.279 | 56.404 | 56.404 |
| XRP 2019 | 58.100 | 55.407 | 55.407 | 55.407 | 56.146 | 55.407 | 56.146 | 55.407 | 55.143 | 55.701 |
| XRP 2020–21 | 56.684 | 57.433 | 57.433 | 56.869 | 57.723 | 57.433 | 57.288 | 57.433 | 57.532 | 57.402 |
| LTC 2019 | 53.709 | 54.407 | 54.407 | 54.407 | 54.407 | 54.407 | 54.407 | 54.407 | 54.129 | 54.407 |
| LTC 2020–21 | 53.245 | 53.661 | 53.661 | 53.661 | 53.775 | 53.661 | 53.775 | 53.661 | 53.433 | 53.791 |

## BTC, fenêtre récente : diagnostic du plafond de veto

Sur 731 jours (333 non-hausses et 398 hausses), 43 bascules nominales, 27 réparations et 16 dommages : BA58,891 %. Le veto hypothétique parfait, calculé avec les réponses, atteindrait 61,146 %, et doit retirer **au moins huit dommages sans retirer aucune réparation**, en prenant les poids les plus favorables. Sept ne suffisent pas. Aucun algorithme causal ne sait nécessairement lesquels. En 2019, même parfait le plafond est 53,781 %. Le problème est la sélection des dates et non le simple budget.

| Bras | Réparations / dommages vs LAST | Borne vs LAST pp | Borne vs nominal | Borne vs PEER | Borne vs RAW |
|---|---:|---:|---:|---:|---:|
| EXACT-ONLINE-BAL | 27/16 | 0.178 | 0.000 | -0.700 | -0.102 |
| VETO-DELAY1 | 26/16 | 0.106 | -0.373 | -0.930 | -0.370 |
| VETO-DELAY7 | 26/16 | 0.106 | -0.373 | -0.930 | -0.370 |
| VETO-DELAY30 | 25/15 | 0.128 | -0.515 | -1.055 | -0.498 |
| VETO-CLASS7 | 27/16 | 0.178 | 0.000 | -0.700 | -0.102 |
| INTERSECTION | 25/15 | 0.128 | -0.515 | -1.055 | -0.498 |
| MAJORITY | 26/16 | 0.106 | -0.373 | -0.930 | -0.370 |
| UNION | 29/20 | -0.379 | -0.772 | -1.018 | -0.437 |
| LAG-DISAGREE-VETO | 27/16 | 0.178 | 0.000 | -0.700 | -0.102 |

Les veto 1/7 retirent une bonne réparation, aucun dommage : 58,765 % (26R16D), borne +0,106 pp vs LAST mais −0,373 vs nominal. Veto30/intersection retirent deux bonnes réparations et un dommage : 58,790 %, borne +0,128 vs LAST mais −0,515 vs nominal. Veto classe7 et veto retardé ne changent aucune décision récente, donc ne corrigent rien. Union 58,542 %, 29R20D. Aucun bras nouveau ne dépasse causalement le nominal ou PEER et RAW de manière robuste. En 2019 tous les veto BTC restent non confirmés. ETH récent retire surtout de bonnes réparations ; XRP récent même le veto parfait ne suffit pas (59,956 %), LTC plafonds inférieurs à 60 %. XRP 2019 aurait besoin de 16 dommages parfaits retirés et ne transporte pas. Les huit diagnostics de veto rétrospectifs sont séparés des scores prédictifs ; ce ne sont pas de nouvelles stratégies. Aucune promotion, réserve fermée.

Rejouer `python run.py trame-j1-bitstamp-source.EogYfw trame-d1-btc-later.6M00oh trame-d1-eth-source.yZZk39 trame-d1-eth-later.NMAzZ5 trame-j1-xrp/daily trame-j1-ltc/daily`. Agrégats uniquement.
