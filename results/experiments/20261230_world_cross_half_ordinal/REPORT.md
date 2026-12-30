# WORLD J1 · Rang ordinal inter-moitiés du propre actif et de ses pairs

**Résultat négatif.** La comparaison des rangs entre deux moitiés de huit rendements ne transporte pas de gain vers le panel, même si les codes entre propre actif et facteur divergent souvent.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](results.json) · [Parent visibilité](../20261230_world_relative_return_visibility/REPORT.md). Préenregistrement `3aa9db88714a3d00fcb0cd1be07b4840e4370fd5`, code retrouvé à l'identique avant calcul. 24/24 BA LAST/COUNT/RES-Q exactes. Seize SHA vérifiés, 6 561 mots synthétiques, 188 préfixes; 2 replays locaux mono-CPU identiques 2,715/2,455 s, SHA-256 du fichier de sortie local `107c41da83cefd8646ec025131e702ecc42dae76f6415801f7773312f7f1fa3b`. Agrégats JSON publiés, aucune sortie par date. Python 3.12.16, NumPy 2.3.5, TRAIN 148 dates par actif ; 64 nouveaux scores et 24 rejeux. Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP_2018_21 LTC_2018_21` (répertoires des fichiers annuels JSON déjà qualifiés).

| BTC 2020–21 | BA % | Borne gain LAST (pt) | Borne gain COUNT (pt) | Appui TRAIN /731 | Plafond soutenu % |
|---|---:|---:|---:|---:|---:|
| LAST | 57,362 | — | — | — | — |
| COUNT | 57,365 | — | — | — | — |
| RES-Q | 57,362 | 0,000 | -2,303 | 731 | 57,362 |
| OWN-CROSS | 54,951 | -4,284 | -5,048 | 493 | 57,362 |
| PEER-CROSS | 53,590 | -5,857 | -6,767 | 493 | 57,362 |
| DIFF-CROSS | 55,030 | -4,547 | -5,102 | 558 | 58,225 |
| RES-CROSS | 51,908 | -8,749 | -8,883 | 587 | 57,362 |
| JOINT-CROSS | 57,362 | 0,000 | -2,303 | 469 | 57,362 |
| DIFF-ROT | 53,152 | -7,293 | -7,166 | 598 | 58,222 |
| DIFF-LAG7 | 55,395 | -4,424 | -4,676 | 529 | 57,362 |
| RES-INTER | 53,617 | -8,466 | -8,236 | 667 | 58,201 |

- 392/731 codes OWN/PEER distincts ; JOINT exact LAST sur BTC dans les deux fenêtres (0 réparation,0 dommage). DIFF récent 55,030 %,40 réparations classe1 contre49 dommages classe0, borne −4,547 pt LAST. RES-CROSS 51,908 %,89R/133D, borne −8,749. Le contrôle DIFF-LAG7 obtient 55,395 %, meilleur nominalement que DIFF ; aucune borne positive.
- Au total 4/64 alias de décisions LAST, 0/64 borne positive LAST, 1/64 positive COUNT (ETH PEER-CROSS 2019, +0,209, négative LAST), aucune simultanément. Aucun score ≥60 %. Meilleure BA XRP JOINT-CROSS 2019 58,477 %, support190/365, borne absolue55,051 %, gain LAST −2,482 puis54,327 % en 2020–21. C'est inférieur au résultat nominal du précédent graphe résiduel, qui n'avait pas été confirmé.
- Plafond libre du témoin XRP DIFF-ROT 2019 61,576 %, mais plafond avec appui TRAIN59,683 %, score observé48,009 % et appui233/365. Le plafond de cellules repose rétrospectivement sur la cible ; ne pas le présenter comme performance. Maximum de plafond soutenu du panel59,683 %, BTC récent58,225 %. Aucun ajustement post-hoc, réserve fermée, pas de promotion.
