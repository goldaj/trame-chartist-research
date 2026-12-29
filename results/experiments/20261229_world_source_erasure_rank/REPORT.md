# Monde · Rang après effacement d'un actif, sans gain de direction

[Protocole avant score](PROTOCOL.md) · [Code](run.py) · [Agrégats](METRICS.json). 16 SHA, 6 561 vecteurs quadruples exhaustifs (6 240 rang 2, 4 032 robustes), 184 préfixes, deux replays bit-identiques (agrégats SHA256 ee766bcbd78016b2e17dbac6cdcd40fa6fbb87fb7a4db5f7e0f2668ca2095231). Rang robuste si au moins trois directions non colinéaires, ou exactement deux directions chacune représentée au moins deux fois. Les quatre actifs proviennent du même marché ; retrait d'actif ≠ retrait de fournisseur indépendant. 14 bras × 8 fenêtres : 112 scores + 8 oracles descriptifs.

| Cible | Période | LAST | COUNT | PEERS | LAST-RANK | LAST-ROBUST | LAST-NONZERO | LAST-DROP-OWN | LAST-ROT | LAST-LAG |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51,005 | 45,337 | 52,368 | 51,005 | 49,026 | 51,005 | 51,005 | 49,342 | 51,005 |
| BTC | 2020–21 | 57,362 | 52,943 | 56,740 | 57,362 | 56,467 | 57,362 | 57,362 | 55,288 | 57,362 |
| ETH | 2019 | 56,510 | 51,904 | 52,593 | 52,692 | 51,876 | 56,510 | 53,681 | 53,925 | 49,578 |
| ETH | 2020–21 | 55,271 | 51,169 | 57,646 | 52,379 | 55,119 | 55,271 | 53,209 | 56,085 | 51,825 |
| XRP | 2019 | 58,100 | 53,899 | 56,267 | 58,100 | 54,351 | 58,100 | 58,100 | 55,362 | 58,100 |
| XRP | 2020–21 | 56,684 | 51,982 | 55,998 | 56,684 | 54,082 | 56,684 | 56,684 | 55,255 | 56,684 |
| LTC | 2019 | 53,709 | 54,032 | 54,332 | 53,709 | 52,748 | 53,709 | 53,093 | 52,748 | 53,161 |
| LTC | 2020–21 | 53,245 | 55,104 | 51,973 | 53,245 | 53,112 | 53,245 | 50,200 | 52,640 | 51,931 |

Sur 365 jours 2019, 229 rang 2, 77 robustes ; sur 731 jours 2020–21, 440 rang 2, 141 robustes. Le filtre réduit donc sensiblement le nombre d'états, il ne sature pas sur cette vraie grille, contrairement à un oracle libre. La rotation des largeurs entre actifs change seulement 11/365 et 34/731 masques de robustesse ; 80 et 155 masques robustes après rotation. Les deux histogrammes marginaux sont conservés mais pas les associations. Retrait du BTC seul : 194 et 355 jours rang 2. LAST-RANK/LAST-NONZERO/LAST-DROP-OWN/LAST-LAG reproduisent LAST sur BTC ; nouvelle information géométrique ne veut pas dire correction directionnelle.

**BTC LAST-ROBUST : 49,026 % puis 56,467 % contre LAST 51,005 % puis 57,362 %.** 9R17D et 25R37D, bornes −4,532/−2,410 pp. En 2020–21, +1,180 pp face à LAST-ROT (borne +0,311) mais reste sous LAST et aucune confirmation en 2019. Tous les LAST-ROBUST sur les quatre actifs sont sous leur LAST. PEERS ETH 57,646 % contre 55,271 %, borne +0,184, résultat déjà vu sur ces mêmes données et sans transport (2019 52,593 contre56,510). Pas une validation indépendante. L'oracle atteint 94,560–100,000 %, purement rétrospectif. Aucun gain transporté, aucune promotion, ne pas refaire les seuils sur ce lot. Réserve fermée ; aucun prix ou résultat par origine publié.

Rejouer `OPENBLAS_NUM_THREADS=1 python run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP_2018_21 LTC_2018_21`.