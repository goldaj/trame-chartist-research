# D1 — Sur deux places, le gain du modèle complet ne se réduit pas aux jours d’ancre fragile

**1 533 jours communs** pré-2022, 53 mois source Binance contrôlés, 36 jours (2,35 %) de désaccord des directions natives BTC/USD et BTC/USDT. Prévisions TWIN et version censurée inchangées.

| Marque et cible natives | TWIN | Censuré | Gain apparié, IC 95 % mensuel | Part du gain sur signes sensibles à la marque (n) | Part du gain sans signe sensible sur aucune place |
|---|---:|---:|---:|---:|---:|
| Bitstamp BTC/USD | 54,299 % | 50,707 % | +3,592 pp [1,303 ; 5,866] | 32,77 % (83) | 70,52 % |
| Binance BTC/USDT | 54,455 % | 49,794 % | +4,661 pp [2,449 ; 6,839] | 33,99 % (78) | 63,20 % |

Sur les 58 jours sensibles sur **les deux** places, +1,177 et +1,178 pp ; sur les 1 430 jours insensibles sur les deux places, +2,533 et +2,946 pp (IC [0,362 ; 4,642] et [0,748 ; 5,090]). Les deux pourcentages par ligne peuvent dépasser 100 % parce que le groupe sensible sur une seule place concurrente peut contribuer négativement ; il ne s’agit pas de proportions de jours. Contrairement au diagnostic horaire de concentration sur petits groupes, à J+1 la plus grande contribution subsiste hors des jours sensibles, même échantillon et mêmes prévisions sur les deux places. Cela ne prouve ni causalité de marché ni transférabilité d’un modèle entraîné. Pas de règle fondée sur ces groupes ex post.

Rejouer le précontrôle UTC local puis `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python /chemin/check.py` depuis racine d’archives pré-2022 ; dépendances [twin_input.py](../20261212_valid_twin_reference_replay/check.py), [order_helper.py](../20261212_d1_signed_order_inversion/order_helper.py) et lecteur Binance du dépôt. Empreinte de la suite ordonnée de 53 hashes fournisseur `240c20ff5e470f6974cfea59764441a151be950a1983dac731df69f58da853bf`. [Protocole](PROTOCOL.md). Aucun accès utilisé pour scorer 2022–26.
