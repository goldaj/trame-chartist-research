# J+1 — Marginalisation des signes de faible amplitude

66 évaluations, deux replays identiques, 3 072 fixtures de complétions, 117 préfixes, entrée FNV8bc16902c74ab2e0, aucune réserve. BA % :

| Bras | 2015 | 2016 | 2017 | 2018 | 2019 | 2020–21 |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 44.059 | 46.932 | 46.597 | 55.632 | 48.995 | 57.362 |
| COUNT8 | 55.274 | 54.954 | 49.180 | 51.347 | 50.239 | 52.992 |
| WORD8 | 50.239 | 54.249 | 50.761 | 51.721 | 57.104 | 50.078 |
| MARG-LOW1 | 48.878 | 53.736 | 50.486 | 50.709 | 52.086 | 51.904 |
| MARG-OLD1 | 45.404 | 56.401 | 56.061 | 50.108 | 54.230 | 50.005 |
| MARG-LOW2 | 48.762 | 51.822 | 51.054 | 48.079 | 53.747 | 51.056 |
| MARG-OLD2 | 47.880 | 50.696 | 48.488 | 53.613 | 54.793 | 50.207 |
| COUNT-LOW1 | 57.953 | 52.894 | 48.319 | 47.879 | 52.466 | 50.520 |
| COUNT-OLD1 | 46.132 | 56.639 | 50.747 | 48.380 | 53.182 | 53.807 |
| COUNT-LOW2 | 53.681 | 54.304 | 46.689 | 51.859 | 53.378 | 52.389 |
| COUNT-OLD2 | 51.022 | 50.412 | 49.394 | 50.757 | 53.880 | 54.577 |

**Aucun avantage transporté de l'effacement par amplitude.** Le choix dynamique n'est pas alias du témoin : sur 731 jours récents, 626 masques LOW1 et 697 LOW2 diffèrent du masque OLD. Pourtant MARG-LOW1 51,904 % contre WORD8 50,078 % (borne −1,205 pp contre WORD8), OLD1 50,005 % (borne −1,034 pp contre OLD), LAST57,362 %. COUNT-LOW1 2015 atteint 57,953 % contre OLD1 46,132 % et WORD50,239 (bornes +5,531 et +0,826 pp) mais sous critère vsCOUNT8 (borne −0,916). En 2020–21 il tombe à 50,520 % (169R226D vsLAST). MARG-OLD1 en 2017 56,061 % donne des bornes positives contre LAST/COUNT/WORD, alors que LOW1 50,486 est inférieur : l'âge peut être plus utile que la faible amplitude sur ce lot. WORD8 2019 57,104 % (bornes +3,644/+1,618 pp vs LAST/COUNT) puis 50,078 sur le lot récent. Aucun des bras LOW ne satisfait le gain transporté contre témoins. Le mécanisme de sélection par amplitude n'étant pas modélisé dans la loi complète, la marginalisation est un test de robustesse, non une estimation de probabilité de réception. Ne pas retuner.

[Protocole](PROTOCOL.md) · [Code](run.js) · [Mesures](metrics.json)
