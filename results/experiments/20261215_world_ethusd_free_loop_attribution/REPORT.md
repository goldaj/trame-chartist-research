# WORLD · Les cinq corrections ETH/USD 2021 dépendent bien du token

Attribution à paramètres figés sur la paire ETH/USD Bitstamp, modèle 2018–19, 365 jours de test 2021. Désactiver la contribution de la boucle, sans réajuster l’intercept ni les autres poids, annule les cinq changements. Tous étaient sur des jours où la valeur brute de boucle était non nulle ; un changement dans chacun de cinq mois distincts.

| Bras | Précision équilibrée | Réparées / dégradées |
|---|---:|---:|
| Rendements seuls | 55,227 % | 0 / 0 |
| Boucle libre complète | 56,527 % | 5 / 0 |
| Même modèle, contribution de la boucle neutralisée | 55,227 % | 0 / 0 |
| Rendements seuls + contribution isolée de la boucle | 56,222 % | 5 / 1 |

Le témoin uniformément réparti dans les mêmes strates mois × sens de la référence obtient cinq réparations sur cinq avec une probabilité conditionnelle de **1,37 %**. Ce chiffre est descriptif : le contraste a été isolé après les tests multi-actifs et n’est pas préenregistré sur une nouvelle période confirmatoire. L’effet ne se reproduit pas en 2020 (5/5 modèle complet ; 4/7 contribution seule), et avec le train court le modèle ne change aucune direction les deux années. Piste localisée, non robuste. Aucun résultat BTC ou horizon H+1 n’est déduit.

Rejouer `OPENBLAS_NUM_THREADS=1 python check.py chemin/world_eth_native_numeraire_matched/check.py répertoire_ETHBTC répertoire_ETHUSD`. Empreintes et agrégats uniquement, réserve fermée.
