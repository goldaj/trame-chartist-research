# Multi-actifs · mêmes pairs directionnels, relation réelle ou retardée

[Protocole](PROTOCOL.md) fixé à `5ff573d7a5c7bdea4aefcb0906b59b57c9d9e7db`; [code](check.py), [agrégats](metrics.json). 64/64 résultats parent identiques; 32 évaluations supplémentaires. 16 SHA,225 géométries,15625 triplets,125000 partitions par signe,188 préfixes; 2 exécutions identiques 1,424/1,508 s SHA256 `098a99af40d62fda59fccf3e60660d34291313d450fd93e9a3b5d324be9050b7`.

| Actif et période | LAST % | COUNT % | SAME % | SAME-LAG % | OTHER % | OTHER-LAG % |
|---|---:|---:|---:|---:|---:|---:|
| BTC 2019–2019 | 51.005 | 51.651 | 48.876 | 51.005 | 51.005 | 51.005 |
| BTC 2020–2021 | 57.362 | 57.365 | 55.079 | 57.362 | 57.362 | 57.362 |
| ETH 2019–2019 | 56.510 | 52.652 | 56.961 | 56.510 | 56.510 | 56.510 |
| ETH 2020–2021 | 55.271 | 57.356 | 52.466 | 55.271 | 55.271 | 55.271 |
| XRP 2019–2019 | 58.100 | 56.267 | 51.848 | 58.100 | 58.100 | 58.100 |
| XRP 2020–2021 | 56.684 | 55.998 | 50.779 | 56.684 | 56.684 | 56.684 |
| LTC 2019–2019 | 53.709 | 54.557 | 52.162 | 53.709 | 53.709 | 53.709 |
| LTC 2020–2021 | 53.245 | 51.372 | 53.529 | 53.245 | 53.245 | 53.245 |

Sur BTC récent SAME 55.079 contre LAST 57.362, borne −4,430 pp vs LAST et −4,891 vs COUNT ; 447 codes différents du témoin même groupe retardé, qui reproduit LAST. Sur XRP 2019, SAME51,848 vs SAME-LAG58,100 (alias LAST) ; borne −11,647. Aucun des 16 bras réels n'a une borne positive contre son témoin retardé. Sur les 32 nouveaux scores : 0 borne positive LAST, 3 COUNT, 0 conjoint, 24 alias LAST, 0 BA≥60, 0 plafonds supportés≥60. Ces groupes directionnels ne donnent pas de gain transportable. Le lag conserve la composition à t, pas les marges internes de chaque mot : ne pas l'appeler permutation conditionnelle exacte. Réserve fermée, aucune promotion.
