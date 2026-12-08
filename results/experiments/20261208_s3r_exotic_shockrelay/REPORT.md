# H1-470 · SHOCKRELAY : le relais différé entre places n’améliore pas la direction

Sur 36 268 fenêtres ajustables, 1 129 occurrences de relais d’une heure : 598 Bitstamp→Binance et 531 Binance→Bitstamp. On recense 20 647 coïncidences synchrones classées par amplitude relative, et 3 848 relais si Binance est décalé d’une semaine. Les fenêtres se chevauchent ; ces nombres ne sont pas des événements indépendants. Le témoin retardé augmente les chocs non simultanés éligibles ; son total ne mesure pas un meilleur délai économique.

| Bras sur 43 800 origines | Direction H+1 équilibrée | Brier ↓ |
|---|---:|---:|
| CUT | 55,714 % | 0,245642 |
| Relais retardé d’une heure | 55,625 % | 0,245646 |
| Chocs synchrones | 55,603 % | 0,245651 |
| Binance décalé de sept jours | 55,616 % | 0,245650 |
| Marges simples | 55,621 % | 0,245647 |

L’écart entre relais et synchronisme est +0,022 point (IC apparié mensuel [−0,035 ; +0,081]), et le relais reste sous CUT (−0,089 point ; IC [−0,167 ; −0,014]). Ce test ne permet pas d’inférer une avance infra-horaire entre places.

[Protocole](PROTOCOL.md), [définition du témoin](CONTROLE.md), [code](../../../research/token_grammar/shockrelay_h1.py), [agrégats](metrics.json). Deux répliques identiques ; appariement et fenêtre causale vérifiés. Une fixture a été corrigée avant lecture BTC pour compter un relais réciproque valide. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/shockrelay_h1.py exotic470/a`. Réserve fermée ; pas de sortie par origine.
