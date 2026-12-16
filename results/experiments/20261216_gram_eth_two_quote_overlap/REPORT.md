# GRAM — Les deux baisses ETH ne donnent pas deux confirmations indépendantes

En log, à prix appariés et sans résidu de triangle, « ETH baisse contre USDT et contre BTC » signifie **rendement ETH/USDT < min(0, rendement BTC/USDT)**. Si BTC/USDT monte, la deuxième condition est automatique dès qu’ETH/USDT baisse. Si BTC baisse, elle exige qu’ETH baisse encore plus. Le filtre décrit donc une sous-performance conditionnelle, pas deux votes indépendants.

Contrôle sur 441 couples synthétiques de rendements entiers indépendants : 155 activent le filtre, dont 100 quand BTC monte, 45 quand il baisse et 10 quand il est stable. Parmi les 200 couples de signes opposés, seuls les 100 où ETH est négatif activent le filtre. Ces proportions ne sont pas des fréquences de marché. Avec l’écart de triangle borné à ±1 ou ±2 ticks dans ce jouet, l’activation devient ambiguë sur 20 ou 39 couples. Pour être certaine, exiger un ETH/USDT négatif et une borne supérieure d’ETH/BTC strictement négative.

Cela qualifie l’interprétation du [test J+1 des deux numéraires](../20261216_d1_eth_two_quotes_pressure_gate/REPORT.md). Il faut conserver séparément la composante BTC et le résidu du triangle, au lieu de multiplier le poids de deux signaux qui partagent le même numérateur. Rejeu `python check.py`. Aucun prix historique ni score de marché.
