# H1-889 · COINBASEMINUTEPIN

**Le miroir M1 passe un contrôle natif, pas encore deux.** Test de source seulement. Trois dates figées, un GET miroir et un GET Coinbase Exchange maximum par date, pas de relance. La révision de [l’archive](https://huggingface.co/datasets/Strutf/where-is-my-crypto-going/tree/36fcf0e36b2fc8db0ad876079f924e269d33966f/parquet/btc-usd-1m) est épinglée ; le code de l’auteur n’a pas été exécuté. Seuls les contrôles d’horloge et les agrégats sont publics.

| Journée UTC | Résultat |
|---|---|
| 20 juillet 2015 | Empreinte du fichier confirmée ; 1 220 minutes négociées sur 1 440. Dans la fenêtre native de quatre heures : 192 minutes à volume positif, **192/192 conformes sur tous les champs**, aucune différence de couverture à volume positif. Coinbase renvoie 48 bougies à volume nul dans cette fenêtre, dont le miroir n’invente pas les cours, et une ligne hors borne écartée. |
| 10 avril 2019 | 1 440 minutes miroir ; **24/24 heures** réagrégées correspondent à l’archive Coinbase H1, volumes inclus. GET de comparaison natif M1 en erreur réseau ; l’égalité H1 ne valide pas toute la trajectoire minute. Aucun M5 dans le cache H1-883 pour cette date. |
| 10 février 2021 | Requête Coinbase M1 obtenue ; GET du fichier du miroir en erreur réseau. Pas de comparaison minute ni M5 pour ce pilote. |

Le [contrat des bougies Coinbase](https://docs.cdp.coinbase.com/api-reference/exchange-api/rest-api/products/get-product-candles) ne garantit pas une minute par intervalle ; les bougies sans volume restent hors corpus traité. Une minute manquante n’est pas propagée. Quatre réponses utiles, environ 95 Kio hors installation du parseur ; DuckDB 1.4.3 depuis PyPI, aucun chargement d’extension. Le premier jour illustre que remonter plus loin n’apporte pas forcément des heures M1 complètes. Ne pas élargir aux 20 semaines avant d’obtenir le second rapprochement natif et la vérification des frontières. Les réponses déjà obtenues restent en cache : pas besoin de recharger les quatre réussites.

[Protocole avant acquisition](PROTOCOL.md) · [Code](../../../research/token_grammar/coinbaseminutepin_h1_889.py) · [Agrégats et empreintes](metrics.json). Deux agrégats identiques à partir du cache. Aucun entraînement, score ni nouvelle grammaire, aucune réserve 2022–26 ni attribution de droits de redistribution. Depuis la racine, avec DuckDB 1.4.3 et le cache privé : `python research/token_grammar/coinbaseminutepin_h1_889.py audit CACHE /tmp/trame-coinbaseminutepin.json`.
