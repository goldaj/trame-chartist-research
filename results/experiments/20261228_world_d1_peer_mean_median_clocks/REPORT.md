# Monde J+1 — horloges moyenne/médiane des pairs : pas d'avantage robuste

[Protocole avant score](https://github.com/goldaj/trame-chartist-research/blob/365febd7a7203eaede3b58af69e95729c6c17c0d/results/experiments/20261228_world_d1_peer_mean_median_clocks/PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json)

88 évaluations, 16 SHA, 18 026 fixtures / 413 416 contrôles, 949 durées retardées exactes. BTC/ETH/XRP/LTC, 330 puis 695 TRAIN communs, 365 puis 731 DEV. Unités natives exactes par fractions ; chaque pair émet signe net, signe médian, longueur et âge. Comparaison sur la même cible et les mêmes jours ; pas de mélange du niveau des prix.

| Actif / DEV | LAST | COUNT | MED-VOTE | UNIT | FIX | LAG horloge | LAG token | MED-SIDE | FRESH | LENGTH | JOINT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51,005 % | 51,968 % | 49,657 % | 48,265 % | 49,958 % | 49,107 % | 48,977 % | 47,351 % | 51,220 % | 52,433 % | 48,748 % |
| ETH 2019 | 56,510 % | 53,396 % | 49,965 % | 54,491 % | 53,053 % | 50,915 % | 48,417 % | 53,053 % | 48,820 % | 51,398 % | 49,024 % |
| XRP 2019 | 58,100 % | 56,689 % | 52,866 % | 50,498 % | 55,370 % | 54,578 % | 48,401 % | 53,296 % | 54,525 % | 56,320 % | 48,462 % |
| LTC 2019 | 53,709 % | 54,332 % | 54,384 % | 54,820 % | 52,035 % | 54,700 % | 52,140 % | 52,237 % | 54,474 % | 51,772 % | 51,614 % |
| BTC 2020–21 | 57,362 % | 59,011 % | 51,889 % | 55,278 % | 56,927 % | 52,490 % | 54,276 % | 55,180 % | 57,668 % | 52,640 % | 54,013 % |
| ETH 2020–21 | 55,271 % | 55,506 % | 56,556 % | 56,252 % | 54,110 % | 53,959 % | 55,284 % | 57,109 % | 54,429 % | 56,542 % | 54,526 % |
| XRP 2020–21 | 56,684 % | 57,029 % | 53,880 % | 55,037 % | 53,961 % | 54,543 % | 53,841 % | 58,226 % | 56,456 % | 56,887 % | 54,464 % |
| LTC 2020–21 | 53,245 % | 51,533 % | 52,912 % | 52,930 % | 52,054 % | 51,512 % | 52,983 % | 53,775 % | 51,521 % | 53,140 % | 52,727 % |

**BTC 2020–21** : 353 fermetures pairs MED, 331 UNIT, 546 FIX ; MED votes différents UNIT sur 239/731 jours, FIX sur 478, CLOCK-LAG sur 328. MED-VOTE 51,889 % vs COUNT 59,011 %, −52 bonnes réponses nettes, borne −10,014 points. FRESH meilleur enrichissement (57,668 %) mais sous COUNT. En 2019 le candidat MED est déjà en retrait : pas de transport des gains locaux du BTC seul.

**Autres actifs :** ETH MED-SIDE 57,109 % vs COUNT 55,506 %, +10 bonnes réponses nettes, borne −0,818 point ; XRP 58,226 % contre 57,029 %, +9 nettes, borne −0,824. LTC MED-SIDE 53,775 % vs COUNT 51,533 %, +16 nettes, borne +0,102 point, mais la borne contre LAST est -1,707 % et les contrôles UNIT/FIX ne sont pas dépassés avec borne positive. En 2019 aucun de ces trois effets n'était confirmé. Pas de sélection de cible gagnante.

Aucune promotion ni retune. `python run.py BTC18_19 BTC20_21 ETH18_19 ETH20_21 XRP LTC`. Le résultat BTC ne démontre pas qu'un autre découpage mondial ne peut fonctionner ; il démontre que cette horloge particulière ne suffit pas. Pas de nouvelle acquisition, prix, prévisions individuelles, réserve ou ordres.
