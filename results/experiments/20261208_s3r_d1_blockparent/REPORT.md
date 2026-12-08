# D1-377 · BLOCKPARENT : le pic horaire ne bat pas le mouvement net du bloc

Quand la taille d’un mot de quatre heures est définie par sa bougie la plus ample, plutôt que son rendement net, le lien du dernier mot change dans 41,15 % des fenêtres ajustables. Les deux arbres ont pourtant une profondeur moyenne de 0,62 et 0,61 et environ 52 % de racines.

| Bras sur 1 826 jours | Direction J+1 équilibrée | Brier ↓ |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| Pic horaire | 53,173 % | 0,247663 |
| Mouvement net du bloc | 53,478 % | 0,247836 |
| Pic horaire désynchronisé | 51,902 % | 0,247953 |
| Marges simples | 52,707 % | 0,247774 |

Le Brier est meilleur en brut, mais la direction ne l’est pas : −1,347 point contre TWIN (IC apparié mensuel [−3,188 ; +0,450]), −0,305 point contre la version mouvement net (IC [−2,061 ; +1,361]). Même la différence face au témoin désynchronisé (+1,271 point) n’est pas établie (IC [−0,766 ; +3,254]).

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/blockparent_d1.py), [agrégats](metrics.json). Deux répliques identiques ; distinction synthétique, égalité, unité et garde vérifiées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/blockparent_d1.py daily377/a`. Réserve fermée ; pas de sortie par origine.
