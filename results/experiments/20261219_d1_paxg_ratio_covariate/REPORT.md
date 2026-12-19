# J+1 : l'or tokenisé ne corrige pas la direction BTC/USD sur ce lot

81 origines d'ajustement, 364 dates 2021 évaluées et 445 étiquettes BTC/USD parfaitement appariées à la banque après [raccord sur la vraie clôture cible](LABEL_CLOCK.md). Modèles et données prix seules, [protocole](PROTOCOL.md) et [horloge](CLOCK.md). Deux exécutions identiques.

| Modèle | Exactitude équilibrée | S1 | S2 | Réparations / dégradations vs BTC simple |
|---|---:|---:|---:|---:|
| TWIN gelé | 55,84 % | 56,92 % | 54,81 % | — |
| BTC simple | 50,88 % | 52,78 % | 48,95 % | — |
| + ratio synthétique BTC/PAXG | 50,34 % | 51,68 % | 48,95 % | 0 / 2 |
| + paire BTC/PAXG directe (inverse) | 50,61 % | 52,23 % | 48,95 % | 0 / 1 |
| + ratio synthétique retardé de 7 jours | 50,89 % | 52,23 % | 49,52 % | 1 / 1 |

**Pas de promotion.** Les signaux or non retardés ne réparent aucune décision du témoin simple. Le ratio synthétique perd 0,54 point contre BTC simple, borne inférieure unilatérale par blocs −1,08 point. La paire directe perd 0,27 point, borne −0,55 point. La version retardée ne constitue pas un gain vérifié. Aucun modèle refait n'approche TWIN sur les mêmes dates. Il s'agit d'une variable seule, un petit échantillon d'ajustement et une marge de 24 h, pas d'une conclusion sur l'or, la macro ou les approches intrajournalières. La réserve 2022–2026 reste fermée.

[Code](run.py) · [Agrégats et empreintes](aggregate.json). Exécuter depuis la racine des archives gelées décrites dans le code avec un seul thread CPU. Aucune sortie de prix ou de prévision unitaire publiée.
