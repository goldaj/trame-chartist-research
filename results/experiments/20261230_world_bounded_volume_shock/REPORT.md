# Chocs bornés du volume propre et des pairs (WORLD J+1)

[Protocole gelé](PROTOCOL.md) · [Code](run.py) · [Agrégats](results.json) · [préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/48ead25e5a3db2dc94abfa4ba22d3625581f490e)

**Aucun gain robuste.** 48 nouveaux scores +184 replays (232). 16 SHA, volumes positifs, 6 561 fixtures anciennes et 6 561 nouvelles (distinctions DOT/HALF/ENERGY 5 142/5 072/6 558), 188 contrôles de préfixe. Deux exécutions identiques 9,772 s et 9,754 s, SHA-256 2a94140d948137f664c9ebc0eb2045ef6f5b5862af3114c924269d4804df0810. 184/184 BA parent reproduites. 

| Test | n | LAST | COUNT | DOT | DOT-ROT | HALF | HALF-ROT | ENERGY | ENERGY-ROT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 365 | 51,005 | 51,651 | 51,005 | 51,005 | 51,005 | 52,663 | 51,005 | 49,905 |
| BTC 2020–21 | 731 | 57,362 | 57,365 | 57,362 | 57,362 | 57,362 | 52,822 | 57,362 | 57,427 |
| ETH 2019 | 365 | 56,510 | 52,652 | 52,023 | 51,898 | 52,927 | 53,020 | 54,816 | 45,558 |
| ETH 2020–21 | 731 | 55,271 | 57,356 | 47,935 | 51,357 | 54,383 | 52,980 | 53,584 | 48,720 |
| XRP 2019 | 365 | 58,100 | 56,267 | 58,100 | 50,935 | 50,822 | 53,884 | 58,100 | 54,186 |
| XRP 2020–21 | 731 | 56,684 | 55,998 | 56,684 | 54,128 | 48,540 | 54,339 | 56,684 | 50,219 |
| LTC 2019 | 365 | 53,709 | 54,557 | 50,473 | 53,709 | 53,709 | 51,246 | 53,709 | 50,098 |
| LTC 2020–21 | 731 | 53,245 | 51,372 | 48,401 | 53,245 | 53,245 | 48,188 | 53,245 | 47,998 |

BTC 2020–21 : les trois bras réels reproduisent LAST **57,362 %** exactement. DOT produit 584 codes différents de HALF-PEER sur 731, appui 620 ; HALF 545, appui 715 ; ENERGY 535, appui 720. Aucune modification de décision. HALF dépasse sa rotation (52,822 %, borne appariée +1,762 pt), mais c'est la rotation qui se dégrade. ENERGY-ROT atteint 57,427 %, avec 59R/70D, R uniquement classe0 et D uniquement classe1 ; borne −2,376 pts LAST et −2,973 COUNT. Une différence de score minuscule ne suffit pas pour conclure.

Meilleure BA 58,100 % XRP 2019, SHOCK-DOT et SHOCK-ENERGY alias LAST ; plafond maximum soutenu 58,742 % ETH 2019 ENERGY-ROT, score réel 45,558 % et borne appariée −15,083 LAST. 18/48 alias LAST, 0 bornes positives LAST ou COUNT ou les deux, aucun score ou plafond soutenu ≥60 %. Les variations bornées sont dimensionnelles seulement par rapport au volume de la même paire, non des flux notionnels. Une rotation n'identifie pas la causalité du marché ; le contrôle conserve la marginale temporelle des pairs sur la fenêtre. Aucune promotion ni retuning ; réserve 2022–26 intacte.
