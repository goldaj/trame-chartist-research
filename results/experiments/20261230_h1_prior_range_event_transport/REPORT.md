# Transport H+1 des relations à la fourchette précédente

**Résultat négatif, famille sans transport.** [Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/676f261fbb73ae92024d8319e194c8cd5fa945cd) · [Code](run.py) · [Agrégats](results.json). 76/76 BA parent identiques, 12 scores supplémentaires (six bras × deux fenêtres), 88 scores/rejeux. 16 SHA, 6 561 mots synthétiques dont 4 122 contrastes différents sous rotation, 525 géométries, 364 préfixes ; deux sorties identiques (16,091 s / 16,923 s, CPU un thread), SHA-256 `c4b62d93f1adea1837a53e80db0d528bb483e68c9b869826ed10ea266ec46a1e`.

| Bras | Août–sept. 2019 BA % | Nov.–déc. 2019 BA % | Codes distincts SIGNED récents /1335 | Changements vs LAST récents | Plafond double récent % |
|---|---:|---:|---:|---:|---:|
| LAST | 54,954 | 57,019 | — | — | — |
| COUNT8 | 55,268 | 57,022 | — | — | — |
| PRIOR-SHIFT | 54,954 | 57,019 | 1094 | 0 | 57,019 |
| PRIOR-SHIFT-ROT | 54,954 | 57,019 | 1101 | 0 | 57,128 |
| PRIOR-CLOSEOUT | 54,954 | 57,019 | 1084 | 0 | 57,700 |
| PRIOR-CLOSEOUT-ROT | 54,954 | 57,019 | 1069 | 0 | 57,798 |
| PRIOR-REJECT | 54,954 | 57,019 | 1066 | 0 | 58,213 |
| PRIOR-REJECT-ROT | 54,848 | 55,843 | 1058 | 41 | 57,181 |

Les trois bras réels, chacun sur les deux fenêtres, **sont exactement les décisions du LAST ajusté** (54,954 puis57,019 %, support double 1 335/1 335 pour tous les bras). Il en va de même des deux rotations SHIFT et CLOSEOUT, soit 10/12 alias. Le seul mouvement vient du témoin REJECT-ROT : 30 décisions (15R15D) puis 41 (13R28D, classe0 13R0D, classe1 0R28D). Le gain apparent de REJECT sur sa rotation récente (+1,177 pp, borne +0,465) est donc une dégradation du témoin et non une amélioration du réel. Premier lot borne −0,586 vs rotation. Face à COUNT8 tous les vrais bras ont bornes négatives dans les deux fenêtres ; aucun b positive vs LAST ou COUNT8. Max plafond soutenu 58,213 % REJECT récent, réel57,019 %, 0/12 BA ou plafond ≥60 %. Les 1 049–1 117 codes différents de SIGNED par fenêtre n'apportent pas une seule bascule utile, malgré le soutien complet.

Le test ne déduit aucun ordre intrabougie. J1 avait donné des différences réelles face à ses rotations mais était également sous LAST ; le transport horaire ne les transforme pas en prédicteur. Pas de nouveau seuil, pas de promotion, réserve 2022–26 fermée.

Rejouer `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py BTC_H1_2018H1 BTC_H1_2018Q3 BTC_H1_2018Q4 BTC_H1_2019`. Quatre dossiers des réponses mensuelles Bitstamp déjà qualifiées, SHA dans le code ; aucun prix, résultat par origine ou poids publié. Pas de conclusion financière.
