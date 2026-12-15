# WORLD · Le désaccord BTC–ETH ne généralise pas pour prévoir ETH
 
| Bras | 2021 S1 (4 278 h) | 2021 S2 (4 363 h) |
|---|---:|---:|
| ETH seul | 52,090 % | 50,565 % |
| BTC additif | 52,271 % | 50,646 % |
| Désaccord BTC–ETH | 51,184 % | 51,010 % |
| BTC retardé de 24 h dans le désaccord | 51,235 % | 50,545 % |

Le désaccord dégrade le premier semestre de 0,906 point (IC95 % −2,391 à +0,577), puis gagne 0,445 point sans signal établi (IC95 % −0,626 à +1,548). Ajouter BTC brut change 891 et 821 décisions, et ne gagne que 0,181 et 0,080 point : le volume de décisions changées ne suffit pas. Même support pour tous les bras, 8 641 heures contre 8 735 cibles disponibles avant appariement et 8 616 origines TRAIN. Aucune conclusion BTC, ni réserve ouverte. Horloge de disponibilité conservatrice à t−1h, pas d'horodatage de réception observé. Fixture tardive/manquante passée.

[Protocole](PROTOCOL.md) fixé au commit `7f2a5912ab78c2151acbc13c6184016412d5ad68`, [mesures et empreintes](metrics.json), [code](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_ETH_2020 DOSSIER_ETH_2021 DOSSIER_ETH_COMPLEMENT DOSSIER_BTC`. Archives spot Binance ETHUSDT/BTCUSDT 1h 2020–21 avec leurs CHECKSUM officiels, plusieurs répertoires ETH acceptés, puis un seul dossier BTC.