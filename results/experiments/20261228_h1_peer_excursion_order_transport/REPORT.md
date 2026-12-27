# Transfert H+1 du vote d'excursions des pairs

[Protocole préalable](PROTOCOL.md), `036368b5e053766078475038e61feb47959775cd`. 24 ajustements, 1 424 heures TRAIN août/sept2019, 1 413 TEST nov/déc, trois actifs ; 256 fixtures, 8 736 mots REL constants. Même support, pas d'octobre imputé.

| Actif | LAST | COUNT | PEER-ORDER | PEER-DOM | COUNT-ORDER | OWN-ORDER | LAG-ORDER | REV-ORDER |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 56,977 % | 55,723 % | 55,286 % | 56,904 % | 52,010 % | 54,510 % | 53,298 % | 55,081 % |
| LTC | 53,721 % | 53,721 % | 52,004 % | 53,721 % | 53,116 % | 53,620 % | 53,470 % | 52,848 % |
| ETH | 54,794 % | 54,508 % | 52,818 % | 54,866 % | 54,931 % | 54,508 % | 54,768 % | 54,169 % |

**Pas de transfert H+1 de PEER-ORDER.** BTC 55,286 % vs COUNT 55,723 %, borne −2,038 points, exactitude brute −0,354 point, 189 choix changés ; LAST 56,977 %. Le symbole diffère sur 509/1413 du retard, 277 de la rotation intérieure, 833 de dominance. PEER-DOM 56,904 % dépasse COUNT nominalement de +1,181 point avec borne descriptive +0,255 et +1,132 point d'exactitude brute, mais LAST est supérieur (56,977 %, borne vs COUNT +0,353) ; aucune amélioration démontrée du meilleur témoin local. Pour LTC les deux formes COUNT et PEER-DOM sont exactement LAST. ETH COUNT-ORDER 54,931 vs COUNT54,508, borne négative et LAST54,794. La grammaire n'est pas transposable comme signal confirmé.

Pas de sélection d'actif à partir de ces résultats, test sur dates historiques déjà exploitées. Deux sorties identiques SHA-256 `f725d245cd2de4063db4f384f5d48fb5b7f8ab5b9ba125103f2d1582dab5d1e0`, [code](run.py) et [agrégats](metrics.json), trois répertoires natifs BTC/LTC/ETH, empreintes vérifiées. CUT gelé non apparié, réserve fermée, pas de prix, de poids, de prévision individuelle ni d'ordre. Pas de promotion.
