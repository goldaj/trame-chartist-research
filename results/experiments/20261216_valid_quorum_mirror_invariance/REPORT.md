# VALID — Une source canonique ne suffit pas pour dédupliquer un quorum
Sur **46 656 suites synthétiques**, chaque événement a été relayé une fois avec un retard d’un tick. La famille d’origine est connue. Comparer à la séquence originale, toutes frontières, dates, signes et IDs compris.

- **Nom du flux seul :** toutes les suites reçoivent des tokens supplémentaires ; 6 144 inventent un premier quorum sur une suite qui n'en avait pas.
- **Racine de provenance seule :** aucun premier quorum prématuré, mais **15 168 suites (32,51 %)** ajoutent un token ultérieur. Une copie tardive peut rouvrir le vote consommé.
- **Paire racine + ID stable, filtrée avant tout effet sur l’état :** **46 656/46 656** sorties identiques. Quatre contrôles conservent les confirmations indépendantes à prix et signe identiques.

Ce contrôle ne doit pas servir à déduire une identité d’une coïncidence de prix ou d’horloge. En données réelles : une copie confirmée ne rafraîchit pas l’âge ; une révision officielle doit porter un nouvel identifiant ou une version explicite ; les liens incertains doivent rester marqués. Aucun signal BTC évalué.

[Protocole](PROTOCOL.md) · [Code](check.js) (`node check.js`) · [Résultats](results.json).
