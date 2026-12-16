# GRAM · Le gain subsiste à deux lectures strictement égales

| Deux lectures par trajectoire | Issues certaines | Dont date de coupure certaine |
|---|---:|---:|
| Paire fixe (3,5) | 4 165 | 267 |
| Meilleure paire fixe sur le catalogue (2,6) | 4 308 | 306 |
| Choix adaptatif minimax | 4 363 | 593 |
| Choix adaptatif optimisé pour certifier le plus d’issues | 5 520 | 650 |

Chaque bras effectue 13 122 lectures sur les 6 561 mêmes chemins. La paire fixe qui trouve le plus de vraies coupures est (4,6), avec 426. L’arbre optimisé connaît l’ensemble des chemins compatibles mais n’observe jamais le chemin caché, sauf aux deux points demandés. Il gagne **1 212 issues certaines** (+18,47 points) sur la meilleure paire fixe pour ce critère, dont 344 vraies coupures supplémentaires par rapport à cette paire. C’est une borne constructive dans un catalogue uniforme et fermé, sans distribution de marché ni coût de requête réel. Une grammaire de marché doit fixer son arbre sur TRAIN et comparer son gain sans redater les tokens. Aucun score de marché calculé.

[Protocole](PROTOCOL.md) · [Code](check.js) · [Comptes](results.json). Réexécution : `node check.js`.
