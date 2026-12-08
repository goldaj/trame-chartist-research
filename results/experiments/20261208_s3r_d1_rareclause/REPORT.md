# D1-371 · RARECLAUSE : des fragments fréquents ne rendent pas le mot rare utile

Avec un dictionnaire réappris uniquement sur le passé à chaque pli, les mots rares de quatre heures représentent 1 883 occurrences (8,49 %). Exiger que les deux trigrammes se rencontrent chacun au moins 20 fois en élimine 93,7 % : il en reste 118 sur 22 178 mots (0,53 %), contre 117 après désynchronisation du volume.

| Bras sur 1 826 jours | Direction J+1 équilibrée | Brier ↓ |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| Rareté et trigrammes fréquents | 52,707 % | 0,247774 |
| Même règle, volume permuté | 52,707 % | 0,247774 |
| Rareté seule | 52,376 % | 0,247755 |
| Marges simples | 52,707 % | 0,247774 |

Le bras principal perd 1,814 point contre TWIN (IC apparié mensuel [−3,274 ; −0,466]). Les différences de justesse équilibrée contre les marges seules et le volume désynchronisé sont nulles. Le filtre détecte ses exceptions dans les cas synthétiques, mais ne rend pas les prévisions BTC plus justes ici.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/rareclause_d1.py), [agrégats](metrics.json). Deux répliques identiques ; garde à deux heures et dictionnaire insensible à MONITOR testés. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/rareclause_d1.py daily371/a`. Réserve fermée ; pas de sortie individuelle publiée.
