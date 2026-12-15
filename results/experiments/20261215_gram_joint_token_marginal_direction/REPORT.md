# GRAM : dix points de token exact sans aucun gain de direction

[Protocole](PROTOCOL.md) · [rejeu](check.js) (`node check.js`) · [comptes](metrics.json). Deux régimes synthétiques avec mêmes marges, 55 % de hausse et 60 % de grandes amplitudes, mais de dépendance différente entre signe et amplitude.

| Décodeur | Top-1 du token exact | Direction brute, marges | Direction équilibrée, marges | Log-loss jointe |
|---|---:|---:|---:|---:|
| Distribution fixe | 35 % | 55 % | 50 % | 1,35779 |
| Produit des marges | 35 % | 55 % | 50 % | 1,36115 |
| Conditionné sur le bon régime | **45 %** | 55 % | 50 % | **1,14984** |
| Régimes permutés | 15 % | 55 % | 50 % | 2,07900 |

Tout le gain de log-loss provient de la composante d’amplitude conditionnelle au signe (0,66965 → 0,46170) ; la log-loss du signe reste 0,68814. Lire la direction dans le **signe du token modal** plutôt que dans la somme des deux probabilités de hausse fait même passer la direction brute de 55 % à 50 % dans cet exemple. Le signe réalisé n’est pas livré au modèle ; on le connaît seulement pour décomposer le score après notation.

Implication pour TRAME : sur les replays à quatre classes, rapporter les deux termes de log-loss et prendre la décision directionnelle sur ses marges agrégées. Tester cette attribution avant d’interpréter un progrès du top-1 comme une amélioration directionnelle ou d’extrapoler au score d’objectif. Fixture, pas de résultat BTC, réserve fermée.
