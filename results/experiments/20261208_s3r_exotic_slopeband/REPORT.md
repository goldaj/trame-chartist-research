# H1-686 SLOPEBAND — un changement de pente ferme une phrase

[Protocole](PROTOCOL.md) gelé avant l'essai (3b90add37f990b70485f629bc0bad94345d16778). Une droite passant par la première clôture du fragment doit traverser une bande autour des clôtures suivantes ; la bande est fixée à la moitié de l'amplitude logarithmique du premier bar. L'intersection de pentes vide signifie fermeture à la réception de cette bougie. Le bar déclencheur commence le prochain fragment, sans future durée connue. Le témoin large double la bande, le témoin fixe cesse tous les quatre bars, et la rotation de huit positions porte sur les 15 différences de clôture et leurs amplitudes d'arrivée, première amplitude gardée en place. Quatre marges sont inchangées entre les bras.

| Variante | Précision équilibrée | Brier | Corrections / dégradations vs CUT |
|---|---:|---:|---:|
| base | 55,714 % | 0,245642 | 0 / 0 |
| cross | 55,627 % | 0,245610 | 271 / 311 |
| fixed | 55,668 % | 0,245610 | 218 / 240 |
| margins | 55,658 % | 0,245625 | 150 / 175 |
| rotation | 55,616 % | 0,245613 | 270 / 315 |
| wide | 55,696 % | 0,245591 | 288 / 297 |

**Pas de gain.** Malgré 42 992 signatures modifiées face aux blocs fixes sur 43 056 fenêtres ajustables, la coupe contrainte fait 55,627 % contre 55,668 % fixe et 55,714 % CUT. Écart vs CUT −0,087 point, IC 95 % apparié par mois [−0,184 ; +0,001] point. Bande large et Brier un peu meilleur en descriptif, sans changement du repère. Les taux portent sur 43 800 origines, avec repli CUT si pas d'ajustement.

Même histogramme de différences sur les deux trajectoires synthétiques, signatures différentes. Les émissions effectuées sur le préfixe ne sont pas modifiées par la poursuite du scan ; le moteur est local aux 16 heures, pas un journal continu entre scans. Mutation future hors fenêtre sans changement de champs. Même source Bitstamp H1 et référence, épinglées dans [les métriques](metrics.json), Ridge résiduel mensuel, 20 h d’embargo et minimum 720 TRAIN. Deux exécutions, mêmes métriques et mêmes sorties privées, 9,11 s total à un thread BLAS.

```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/slopeband_h1.py exotic686/a
```

Pas de réserve 2022–26, pas de prix/prévision par cas publiée ni d’intervention de marché.
