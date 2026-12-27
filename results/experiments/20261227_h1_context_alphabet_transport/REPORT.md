# Transfert H+1 de l'alphabet conditionnel D1
27 décembre 2026. **Résultat réel exploratoire, transfert négatif.** [Protocole avant fit](https://github.com/goldaj/trame-chartist-research/blob/cf0fa3803ec5a2861385a602823791df3d2653ee/results/experiments/20261227_h1_context_alphabet_transport/PROTOCOL.md), [runner](run.py), [agrégats et SHA-256 des 16 fichiers](metrics.json).

Sources natives BTC/USD Bitstamp, 2018 12 mois TRAIN (8760 heures brutes, 8751 origines), août–septembre et novembre–décembre 2019 DEV (2928 heures brutes, 2910 origines). Retrait des fenêtres chevauchant début/fin des blocs et trou octobre. Tous les SHA-256 vérifiés avant fit dans le runner, timestamps, paire et OHLCV cohérents. Empreinte dates:labels TRAIN 6f959aae77c1e7b17bad0d183afa6a9d23f49d28449ffc31eb73a924154fcda6, DEV 7f8391b80f04d2c44332aeab0dce292d727b37ea85587ab634cae181a28a6ff9. Même support 1486 non-hausses et 1424 hausses. Fixtures PASS. Deux sorties JSON identiques octet pour octet en Python/NumPy 2.3.5 cloud un fil. Bootstrap 24 h circulaire **stratifié par les deux blocs DEV** (pour préserver le trou d'octobre) ; précision d'implémentation, aucune modification selon les résultats. Aucune réserve ni prédictions par cas publiées.

| Durée | Alphabet | BA % | Août–sept % | Nov–déc % | Δ FIXE pts | Borne basse pts | Réparations | Dégradations |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | FIXE | 56.090 | 54.925 | 57.266 | 0.000 | 0.000 | 0 | 0 |
| 1 | GLOBAL | 55.217 | 53.603 | 56.818 | -0.873 | -1.950 | 208 | 243 |
| 1 | CONTEXT | 55.557 | 54.747 | 56.355 | -0.534 | -1.579 | 186 | 204 |
| 1 | DECALÉ | 55.520 | 55.000 | 56.064 | -0.571 | -1.940 | 228 | 243 |
| 3 | FIXE | 54.497 | 54.184 | 54.797 | 0.000 | 0.000 | 0 | 0 |
| 3 | GLOBAL | 53.142 | 53.180 | 53.114 | -1.355 | -2.565 | 274 | 312 |
| 3 | CONTEXT | 53.046 | 52.386 | 53.705 | -1.451 | -2.589 | 220 | 263 |
| 3 | DECALÉ | 54.064 | 54.166 | 53.968 | -0.433 | -1.484 | 174 | 191 |
| 8 | FIXE | 52.630 | 51.529 | 53.702 | 0.000 | 0.000 | 0 | 0 |
| 8 | GLOBAL | 52.711 | 51.498 | 53.916 | 0.081 | -1.497 | 372 | 379 |
| 8 | CONTEXT | 52.771 | 51.494 | 54.035 | 0.141 | -1.465 | 344 | 348 |
| 8 | DECALÉ | 52.399 | 51.409 | 53.396 | -0.231 | -1.487 | 228 | 238 |
| switch | FIXE | 54.548 | 53.198 | 55.910 | 0.000 | 0.000 | 0 | 0 |
| switch | GLOBAL | 53.703 | 52.156 | 55.237 | -0.845 | -1.910 | 181 | 214 |
| switch | CONTEXT | 53.703 | 52.156 | 55.237 | -0.845 | -1.910 | 181 | 214 |
| switch | DECALÉ | 53.810 | 53.456 | 54.194 | -0.739 | -1.944 | 203 | 221 |

**Meilleur bras : FIXE d=1, 56,090 %** (54,925 % puis 57,266 %), support déjà exploré. CONTEXT dynamique = 53,703 % vs 54,548 % témoin dynamique, −0,845 point. L'effet relatif D1 ne se transporte pas à H+1. Aucun gain établi pour l'alphabet adaptatif ; témoin décalé ne justifie pas une sélection. Référence CUT 55,308 % sur 2020/21, cohortes différentes donc 56,090 % ne constitue pas un dépassement apparié. Ne pas retuner les seuils sur ce lot. Le bloc 2019 ne mesure pas toute une année. Aucun 60 % confirmé, aucun ordre.

Reproduction : `python run.py RACINE_USD_2018_T1T2 RACINE_USD_2018_T3 RACINE_USD_2018_T4 RACINE_USD_2019` (dossiers contenant exactement les JSON mensuels listés dans HASHES ; toute différence d'empreinte déclenche l'arrêt). Pas de téléchargement, ni accès aux données post-2021.
