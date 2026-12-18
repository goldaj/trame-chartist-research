# BTC H+1 : excursions autour d’une corde sans tendance

Test exploratoire gelé par [protocole](PROTOCOL.md) au commit `7584078d5a2647b41a787d33bf55ac65cc2e9bc1`. Les 17 520 labels de MONITOR 2020–2021 concordent avec les clôtures indépendamment relues. TRAIN 26 277 heures, ajustement et normalisation uniquement sur 2017–2019. Rien de la réserve 2022–2026 n’est chargé.

| Bras | Total | 2020 | 2021 | Corrections / dégradations par rapport à CUT |
|---|---:|---:|---:|---:|
| CUT | 55,308 % | 56,830 % | 53,807 % | — |
| Contrôle statique | 55,014 % | 56,356 % | 53,692 % | 576 / 601 |
| Excursions ordonnées | 55,095 % | 56,610 % | 53,602 % | 569 / 581 |
| Excursions après permutation d’incréments | 55,168 % | 56,510 % | 53,851 % | 584 / 583 |

L’ordre réel apporte +0,081 point face aux champs statiques sur le total, mais −0,073 point face à l’ordre permuté et −0,213 point face à CUT. Il perd contre CUT sur les deux années ; aucune promotion. Le témoin permuté ne constitue pas un signal. Le détail des scores, les hashes et la commande `python run.py ROOT BANK` sont reproductibles sans republier les données par observation.
