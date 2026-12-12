# H1 — L’intersection de tubes de prix donne plus de frontières, pas de meilleure direction

17 520 heures MONITOR 2020–21 avec fenêtres clôturées strictement avant l’origine, 26 277 heures TRAIN admissibles. Les intervalles viennent exclusivement des clôtures de transactions, pas de bid/ask.

| Bras | Frontières / fenêtre | BA | Réparées / dégradées | Gain vs CUT, IC 95 % par mois |
|---|---:|---:|---:|---:|
| CUT | — | 55,308 % | 0 / 0 | référence |
| Intersection | 9,263 | 54,959 % | 277 / 342 | [−0,587 ; −0,132] pp |
| Ancre fixe | 7,485 | 55,095 % | 255 / 298 | [−0,501 ; +0,068] pp |
| Cinq minutes fixes | 5,989 | 55,036 % | 137 / 188 | [−0,460 ; −0,085] pp |
| Intersection en ordre inversé | 9,263 | 55,045 % | 157 / 206 | [−0,453 ; −0,059] pp |

Le codec augmente les frontières de **23,75 %** par rapport à l’ancre fixe. Inverser les prix conserve exactement leur nombre **par fenêtre** (le minimum est invariant par inversion), mais change le résumé signé et les dates. À nombre constant, l’ordre réel ne bat pas le témoin inversé et chaque bras reste sous CUT. Ne pas retoucher les paramètres sur ce lot. Ce résultat exclut une variante d’intervalle définie sur les transactions et n’invalide pas une nouvelle observation de fourchettes cotées.

Reproduction : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python /chemin/check.py` depuis racine d’archives pré-2022, mêmes imports et empreintes des séries que [le routeur H1](../20261212_h1_anchor_disagreement_router/REPORT.md). [Protocole](PROTOCOL.md). Toujours sans réserve.
