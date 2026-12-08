# H1-689 LATTICERETURN — le retour simultané du corps et des mèches

[Protocole](PROTOCOL.md) gelé avant l'essai (40c523fb19d666a568910c3a3fcb682fde1ae57c). Une bougie est un pas dans le plan des signes de corps et de mèche nette. Le retour à une coordonnée déjà présente dans le chemin ouvert ferme une excursion (nombre, âge, aire doublée orientée) puis tronque ce chemin à la coordonnée rejointe. La clôture émise reste intacte ; la longueur et le signe de mèche du résidu sont conservés sans durée future. Un témoin conserve le trajet complet, recherchant la dernière occurrence ; l’autre décale le canal mèche d’une heure et remplace sa case initiale par zéro. Aucun accès aux barres futures, quatre marges identiques pour tous les bras. Ce n'est pas le comptage d'extrêmes H1-453.

| Variante | Précision équilibrée | Brier | Corrections / dégradations vs CUT |
|---|---:|---:|---:|
| base | 55,7143 % | 0,2456420 | 0 / 0 |
| cross | 55,7128 % | 0,2456305 | 226 / 229 |
| lag | 55,6583 % | 0,2456368 | 193 / 220 |
| margins | 55,6691 % | 0,2456293 | 171 / 193 |
| noerase | 55,6790 % | 0,2456324 | 196 / 214 |

**Pas de gain.** 55,7128 % contre 55,7143 % pour CUT (−0,0014 point, IC 95 % apparié par mois [−0,0887 ; +0,0927] point). La variante dépasse seulement de manière nominale le témoin sans troncature et le retard ; leurs intervalles comprennent zéro. Elle change 455 décisions face à CUT : 226 corrigées, 229 dégradées. Ce chiffre ne dit pas encore si les corrections sont inédites face à d’autres candidats. Sur 43 800 origines, 43 056 sont ajustables ; même repli CUT.

Vérifications : un rectangle et deux allers-retours avec les mêmes quatre pas donnent une excursion d’aire doublée 2 contre deux d’aire nulle. Prolongement sans changement des fermetures déjà annoncées pendant un scan ; mutation future hors fenêtre sans changement des champs. Scan local, pas un journal continu entre fenêtres. Ridge résiduel mensuel, 20 h d’embargo et 720 TRAIN minimum, [empreintes et métriques](metrics.json), deux replays identiques en 7,13 s total avec un thread.

```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/latticereturn_h1.py exotic689/a
```

Pas de réserve 2022–26, pas de prix/prévision par cas publiée ni d’intervention de marché.
