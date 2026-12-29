# Triangle de relations entre les corps — J+1

Protocole avant fit [33f1d7e8](https://github.com/goldaj/trame-chartist-research/commit/33f1d7e82d35a13616497d26a5f1b9c4fd43f6c3). 54/54 BA parents exactement reproduites ; 48 nouveaux scores, 102 au total, 25 137 fixtures, 116 préfixes; 2 replays exacts (8,785/8,778 s), empreinte source FNV vérifiée. 19 triangles généraux légaux sur27; si un intervalle complet est strictement séparé, ses corps le sont dans le même sens. Les corps centrés sur leur clôture ont toujours un point commun (0), donc BCENTER n'apporte rien à LAST. Les 3 bits DISJOINT-MASK enregistrent uniquement les désaccords de relation et pas leur direction. Réserve fermée.

| MONITOR | LAST | COUNT8 | TRI | BPAIR | BCHAIN | BTRI | BCENTER | BOLDER | BSWAP | BLEGAL | MASK | Codes BTRI/TRI distincts | Codes BPAIR/PAIR distincts |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015–2015 | 44.059 | 55.274 | 44.059 | 44.059 | 44.706 | 47.630 | 44.059 | 45.703 | 47.630 | 47.630 | 45.688 | 170 | 46 |
| 2016–2016 | 46.932 | 54.954 | 46.355 | 48.004 | 47.216 | 43.388 | 46.932 | 48.342 | 43.388 | 43.388 | 49.295 | 163 | 50 |
| 2017–2017 | 53.403 | 49.180 | 53.665 | 53.249 | 52.391 | 46.628 | 53.403 | 51.482 | 46.628 | 46.628 | 55.046 | 199 | 77 |
| 2018–2018 | 55.632 | 51.347 | 54.019 | 49.311 | 48.336 | 47.705 | 55.632 | 52.380 | 47.705 | 47.705 | 51.152 | 196 | 79 |
| 2019–2019 | 48.995 | 50.239 | 47.920 | 49.956 | 49.412 | 54.490 | 48.995 | 49.476 | 54.490 | 54.490 | 50.751 | 206 | 86 |
| 2020–2021 | 57.362 | 52.992 | 56.124 | 52.430 | 51.512 | 56.942 | 57.362 | 53.253 | 56.942 | 56.942 | 55.900 | 374 | 155 |

**Plus de variation mais pas de transport.** BTRI 2019 54,490% vs LAST 48,995 (99R/83D, borne +0,909 pp), vs TRI 47,920 (b +3,237), BPAIR b+0,336, BOLDER b+0,482 ; cependant COUNT8 50,239, borne BTRI−COUNT −0,372. Sur 2020/21, BTRI 56,942% sous LAST 57,362 (76R/85D, b−4,118) mais mieux que BPAIR52,430 et COUNT8 (borne +0,086). DISJOINT-MASK 55,900 récent (65R/78D,b−4,236 LAST), 2016 49,295 (b−0,064 LAST) et 2017 55,046 (b−2,626 LAST). BTRI et TRI divergent sur374/731 codes récents, la relation adjacente sur155/731 ; ancien corps 587/731. 22 codes BTRI TRAIN,18 observés récent et zéro inconnu. BSWAP et BLEGAL produisent exactement les mêmes décisions que BTRI dans les six fenêtres, comme vérifié par les flips zéro. Ce résultat exclut une explication par simple relabeling ou masse du lissage légal, pas toutes les autres causes. Aucun BTRI ne passe tous les témoins préfixés, aucune confirmation de 60%. Ne pas retuner les bornes ou la durée, explorer une information structurelle différente.

Code, tailles d'alphabet, comparaisons appariées, réparations, dommages et supports sont fournis, pas de séries brutes ni d'usage commercial. Les deux replays n'ajoutent pas de preuve indépendante hors échantillon.
