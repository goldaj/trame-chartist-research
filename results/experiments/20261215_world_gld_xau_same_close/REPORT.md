# Or spot et GLD : les signes coïncident à l’heure de la clôture sur ce lot

Clôtures du fonds tirées de l’archive officielle GLD, XAU/USD au milieu bid/ask à la fin de la dernière minute close aux heures indiquées. Entre juin et septembre 2021, 86 séances GLD et 82 paires de séances consécutives dans le même mois, sans heure à plat aux ancres ni paire imputée. Le [calendrier NYSE publié en 2020](https://ir.theice.com/press/news-details/2020/NYSE-Group-Announces-2021-2022-and-2023-Holiday-and-Early-Closings-Calendar/default.aspx) ne signale pas de clôture anticipée sur cette fenêtre.

| Ancre de cotation XAU | Même signe que GLD | Paires au jour civil suivant | Paires franchissant fermeture/ferié |
|---|---:|---:|---:|
| 19 UTC | 77/82 | 63/66 | 14/16 |
| **20 UTC (16 h New York)** | **82/82** | **66/66** | **16/16** |
| 21 UTC | 77/82 | 62/66 | 15/16 |

La comparabilité augmente nettement quand les heures sont synchronisées sur ce lot. Ce sont deux rendements **mesurés sur la même période**, pas une prévision de l’un par l’autre. Ne pas les traiter comme deux observations indépendantes ni extrapoler la concordance parfaite. Le script prend en premier les dates/clôtures GLD pré-2022 (liste JSON obtenue localement par extraction des deux premières colonnes de la feuille officielle), puis les huit CSV XAU (bid/ask pour juin, juillet, août, septembre). Aucune valeur brute redistribuée ni réserve ouverte.
