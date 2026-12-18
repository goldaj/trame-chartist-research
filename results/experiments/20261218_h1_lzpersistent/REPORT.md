# TRAME H+1 : conserver le dictionnaire jusqu'à la fin du jour

**Conserver les phrases précédentes ne fait pas mieux que CUT.** Sur les mêmes 17 520 heures, le dictionnaire persistant donne **54,848 %**, contre **54,724 %** avec réinitialisation horaire, **54,847 %** avec ordre permuté, **54,898 %** pour les seules mesures statiques et **55,308 %** pour CUT. L'écart au dictionnaire horaire est de +0,124 point [−0,064 ; +0,325] ; l'écart à CUT est de −0,460 [−0,746 ; −0,170].

| Variante | 2020 | 2021 | Réparées / introduites contre CUT |
|---|---:|---:|---:|
| CUT | 56,830 % | 53,807 % | — |
| Statiques | 56,420 % | 53,397 % | 282 / 367 |
| Dictionnaire horaire | 56,141 % | 53,327 % | 292 / 407 |
| Dictionnaire persistant | 56,342 % | 53,375 % | 295 / 389 |
| Persistant permuté | 56,450 % | 53,270 % | 300 / 394 |

Le témoin à l'ordre détruit gagne autant au total que l'ordre réel : la petite amélioration par rapport à la réinitialisation ne suffit pas à attribuer un effet à la chronologie. Test d'invariance du préfixe et labels vérifiés ; 26 277 heures TRAIN. Aucun ajustement après test ni lecture de 2022–26.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <archive-bitstamp> <exotic115.npz>`. [Protocole](PROTOCOL.md), [code](run.py), [métriques](metrics.json). Empreintes avant calcul : protocole `2b6ded5920149b5e2e5f3d78aeccd97f7f691591d1920221511006f07d4722b2` ; code `5fbab29219ec9c6c43d5b7a86017075347ca5cc910111c632fc8fb40a9161f5a`.
