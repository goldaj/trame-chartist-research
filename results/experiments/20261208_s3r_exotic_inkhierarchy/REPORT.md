# H1-696 INKHIERARCHY — la hiérarchie s’arrête à quatre heures

[Protocole](PROTOCOL.md) gelé avant l'essai (d6248479feef2cd84e4c10e6c639f828d784c99b). Une bougie ajoute un bloc. Deux derniers blocs contigus de même longueur ne se combinent que si leurs sens de corps correspondent et leurs sens de mèche correspondent, chaque accord supposant des signes non nuls. Une fusion émise reste au journal ; seule la pile de blocs actifs change ensuite. Les témoins suppriment le veto de mèche, suppriment les deux vetos ou retardent la mèche d’une heure. Les quatre tailles possibles et huit marges sont évaluées sur le même support ; aucun signe de la bougie à prédire ne joue sur la coupe.

**35 470** fenêtres ajustables ont une fusion de taille 2, **1 452** une taille 4, **aucune** une taille 8 ou 16 sur 43 056. Le vocabulaire réellement utilisé est donc peu profond malgré les champs disponibles. Les signatures diffèrent dans 41 330 fenêtres du veto corps seul, sans gain de direction.

| Variante | Précision équilibrée | Brier | Corrections / dégradations vs CUT |
|---|---:|---:|---:|
| all | 55,6696 % | 0,2455942 | 349 / 371 |
| base | 55,7143 % | 0,2456420 | 0 / 0 |
| body | 55,7152 % | 0,2455983 | 343 / 345 |
| cross | 55,6938 % | 0,2456033 | 316 / 327 |
| lag | 55,7028 % | 0,2456034 | 321 / 328 |
| margins | 55,6874 % | 0,2456030 | 315 / 329 |

**Pas de gain.** 55,6938 % vs 55,7143 % CUT, −0,0205 point, IC 95 % apparié par mois [−0,137 ; +0,094] point. Le témoin corps seul à 55,7152 % est une quasi-égalité descriptive. Ne pas élargir un modèle pour compenser des profondeurs jamais observées ; une autre règle de compatibilité serait un nouveau test, pas une promotion de celle-ci.

Collision synthétique à inventaire égal, partition contiguë préservée, test de prolongement sans réécriture des événements et mutation hors passé sans effet. Ridge résiduel mensuel sur 43 800 origines, embargo 20 h et 720 TRAIN minimum, repli CUT. [Empreintes et métriques](metrics.json), deux replays privés exacts en 8,17 s ensemble avec un thread.

```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/inkhierarchy_h1.py exotic696/a
```

Pas de réserve 2022–26, pas de prix/prévision par cas publiée ni d’intervention de marché.
