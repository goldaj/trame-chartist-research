# Volume dans le dernier bloc directionnel H+1 — 31 décembre 2026

**Résultat négatif.** 12/12 nouveaux scores reproduisent exactement les décisions du témoin LAST (2 670 heures par famille réelle ou tournée). Les valeurs des codes, elles, diffèrent : 1 030–1 144 cases contre SIGNED sur la première fenêtre, 1 034–1 115 sur la seconde. La rotation appariée conserve la distribution des volumes dans chaque classe de signe ; aucun avantage de l'ordre interne ne subsiste dans le décodage. En novembre–décembre, même l'oracle des cellules de chacune des six variantes n'améliore pas LAST (57,019 %). La limite est ici l'absence de séparation exploitable dans cet alphabet, malgré un support complet, pas la rareté des classes. Ne pas retuner ce lot.

Protocole [gelé](PROTOCOL.md) au commit 47a1f4b900d38b0b1798d1d6b011ebccbdfe60f6, code [run.py](run.py), [agrégats exhaustifs](summary.json). Les quatre scores témoins sont exactement reproduits sur deux fenêtres, 8/8. 12 nouvelles évaluations, 20 total, pas 20 nouvelles grammaires. Aucun accès réserve. CUT gelé 55,308 % à titre descriptif seulement ; vecteurs non appariés.

| Fenêtre | Bras | BA % | R/D vs LAST | Borne vs COUNT pp | Support double | Cap double % |
|---|---|---:|---:|---:|---:|---:|
| 2019AugSep | LAST | 54,954 | — | — | — | — |
| 2019AugSep | COUNT8 | 55,268 | — | — | — | — |
| 2019AugSep | SIGNED | 54,954 | 0/0 | -0,632 | 1335 | 54,954 |
| 2019AugSep | ABS | 54,954 | 0/0 | -0,632 | 1335 | 54,978 |
| 2019AugSep | RUN-REL | 54,954 | 0/0 | -0,632 | 1335 | 55,383 |
| 2019AugSep | RUN-REL-ROT | 54,954 | 0/0 | -0,632 | 1335 | 55,351 |
| 2019AugSep | RUN-SLOPE | 54,954 | 0/0 | -0,632 | 1335 | 54,954 |
| 2019AugSep | RUN-SLOPE-ROT | 54,954 | 0/0 | -0,632 | 1335 | 54,954 |
| 2019AugSep | RUN-EXCESS | 54,954 | 0/0 | -0,632 | 1335 | 55,771 |
| 2019AugSep | RUN-EXCESS-ROT | 54,954 | 0/0 | -0,632 | 1335 | 55,077 |
| 2019NovDec | LAST | 57,019 | — | — | — | — |
| 2019NovDec | COUNT8 | 57,022 | — | — | — | — |
| 2019NovDec | SIGNED | 57,019 | 0/0 | -0,157 | 1335 | 57,019 |
| 2019NovDec | ABS | 57,019 | 0/0 | -0,157 | 1335 | 57,019 |
| 2019NovDec | RUN-REL | 57,019 | 0/0 | -0,157 | 1335 | 57,019 |
| 2019NovDec | RUN-REL-ROT | 57,019 | 0/0 | -0,157 | 1335 | 57,019 |
| 2019NovDec | RUN-SLOPE | 57,019 | 0/0 | -0,157 | 1335 | 57,019 |
| 2019NovDec | RUN-SLOPE-ROT | 57,019 | 0/0 | -0,157 | 1335 | 57,019 |
| 2019NovDec | RUN-EXCESS | 57,019 | 0/0 | -0,157 | 1335 | 57,019 |
| 2019NovDec | RUN-EXCESS-ROT | 57,019 | 0/0 | -0,157 | 1335 | 57,019 |

Toutes les variantes ont 0 réparation/0 dégradation contre LAST et contre leur rotation ; contre COUNT8, 0R/4D en août-septembre (classe1), 1R classe0/1D classe1 en novembre-décembre. Borne absolue des 12 nouveaux scores 52,848 % puis 54,691 %. La rotation est conditionnelle au signe à l'intérieur de chaque mot ; elle ne préserve pas nécessairement l'autocorrélation associée au volume ni le chevauchement de mots. Les deux fenêtres historiques réutilisées ne valent pas validation indépendante.

## Reproduction
Python 3.12.16, NumPy 2.3.5, OpenBLAS/OMP/MKL 1 thread ; 16 SHA256 sources dans summary.json, fichiers locaux qualifiés Bitstamp fournis en quatre racines (2018 S1, T3, T4 et 2019). Commande : `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py ROOT_S1 ROOT_T3 ROOT_T4 ROOT_2019`. Fixtures 6 561 mots, 2 568/1 084/2 002 distinctions de codes à rotation conditionnelle ; test miroir et affine, conservation des listes de volumes intra-classe. 364 vérifications d'invariance de préfixe. Deux exécutions réussies 1,924 et 1,918 s, sorties byte-identiques par cmp, SHA256 bb08ec9f70d761b384de1d6f0c27f569be790091d5201d824ee81852166c8e3a. Aucune prévision individuelle ni données brutes publiées. Aucune promotion.
