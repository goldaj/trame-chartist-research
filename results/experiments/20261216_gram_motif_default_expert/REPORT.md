# GRAM · Un expert neutre amortit les mauvais régimes, sans gagner partout

| Brier ↓ sur 49 152 transitions par générateur | Deux grammaires, filtre parent | Deux, même retour au prior que le menu élargi | Trois, neutre réappris | Trois, compteur 32 réappris | Compteur 32 fixe à 50 % du mélange |
|---|---:|---:|---:|---:|---:|
| Bascule tous les 8 pas | **0,24612** | 0,26428 | 0,25208 | 0,25553 | 0,25133 |
| Bascule tous les 32 pas | 0,19742 | **0,19708** | 0,20423 | 0,20606 | 0,25861 |
| Bruit stationnaire (p = 0,5) | 0,27898 | 0,28732 | 0,25650 | 0,26295 | **0,25202** |
| Répétition stationnaire (p = 0,6) | 0,26598 | 0,27049 | 0,24980 | 0,25181 | **0,24449** |
| Cycle à quatre états (0,8 / 0,2 / 0,5 / 0,6) | 0,23169 | 0,23337 | **0,22594** | 0,22880 | 0,24274 |

Le troisième expert neutre aide au long du cycle à quatre états : **63,01 %** de tokens exacts contre **62,69 %** pour deux règles, encore loin du **67,59 %** avec le régime connu. Dans les tronçons à p = 0,5, il réduit la Brier (0,26396 contre 0,28083), mais n’égale pas le neutre seul (0,25). À p = 0,6 constant, le petit mélange fixe est plus fiable que la sélection adaptative. Quand seules les deux règles spécialisées sont réellement nécessaires, le repli peut dégrader le score. Cette conclusion de compromis ne dépend pas seulement du retour au prior : voir le témoin à cadence identique.

En bref : garder toujours un repère neutre **et** un repère simple en comparaison ; n’ajouter un repli adaptatif qu’avec validation hors des régimes pour lesquels il a été pensé. Les quatre sorties du filtre parent ont été reproduites, 480 mutations de suffixe passent. Une simulation n’est pas un score BTC.

[Protocole](PROTOCOL.md) · [Contrôle de cadence](CONTROL.md) · [Code](check.js) (`node check.js`) · [Brier, exactitude et log-loss](results.json).
