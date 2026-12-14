# BTC–ETH : la pression relative ne permet pas de choisir le bon expert à J+1

Rejeu expansif mensuel, mêmes 89 et 178 origines sur les deux lots et mêmes désaccords pour tous les bras d’un lot (**87** au printemps, **163** en S2). Les trois entrées propres au marché sont calculées sur 24 bougies communes closes avec une heure de garde, sans consulter leur issue future ni celle de TWIN.

| Routeur | Avril–juin 2021 | Juillet–décembre 2021 | AUROC S2 |
|---|---:|---:|---:|
| TWIN | 60,153 % | 55,738 % | — |
| Verdict, marge et compte des experts | 58,010 % | 54,032 % | 0,461 |
| + pression relative BTC–ETH | 52,219 % | 53,413 % | 0,486 |
| + pression retardée de 7 jours | 54,031 % | 52,326 % | 0,465 |

Le bras courant répare **7** cas et en abîme **11** en S2, et perd face au contexte seul. Le P95 du placebo apparié vaut 56,787 % ; le signal courant dépasse sa médiane 52,288 %, sans approcher une preuve transférable. Au printemps il fait pire que le décalage d’une semaine. Les deux actifs proviennent de la même place et peuvent réagir aux mêmes conditions : ils ne constituent pas deux validations indépendantes. Ne pas ajuster de seuil après lecture.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](metrics.json). Rejeu : mêmes arguments que [la ventilation du menu J+1](../20261214_valid_d1_oracle_half_class/REPORT.md). Les sceaux Kraken spot sont vérifiés dans le code ; réserve fermée, aucune valeur source publiée.