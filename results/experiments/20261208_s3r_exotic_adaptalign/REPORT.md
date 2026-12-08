# H1-695 ADAPTALIGN — deux lectures, deux frontières, un coût d’alignement

[Protocole](PROTOCOL.md) gelé avant l'essai (0a549c56180a3b2ec61812fbefb28c4fbfd73dd4). Une lecture corps et une lecture mèche ferment chacune lors d’une répétition non nulle ; elles émettent le signe de somme du fragment et sa date de clôture. Les suffixes non clos ne sont pas promus en mots. Le coût d’édition sur mots clos favorise ceux dont le signe et la date concordent ; la programmation dynamique garde aussi le nombre et la balance signée de ces accords parmi les alignements de coût minimum. Contrairement à [H1-526](../20261208_s3r_exotic_splitvote/REPORT.md), les mots ne suivent pas des blocs fixes de deux heures. Les témoins suppriment la composante d’heure ou déplacent circulairement la seconde lecture de trois heures en gardant son inventaire et ses marges. Ce n’est pas un vote de prévisions.

| Variante | Précision équilibrée | Brier | Corrections / dégradations vs CUT |
|---|---:|---:|---:|
| base | 55,7143 % | 0,2456420 | 0 / 0 |
| cross | 55,6587 % | 0,2455962 | 505 / 534 |
| margins | 55,6621 % | 0,2455922 | 499 / 526 |
| rotated | 55,6606 % | 0,2455928 | 508 / 536 |
| untimed | 55,6580 % | 0,2455940 | 498 / 527 |

**Pas de gain.** Malgré **29 540** signatures différentes face à l’alignement sans heure sur 43 056 fenêtres ajustables, le score change d’environ +0,0006 point. Face à CUT : −0,0556 point, IC 95 % apparié par mois [−0,186 ; +0,080] point. Sans alignement, les marges obtiennent un score nominalement supérieur. Les chiffres couvrent 43 800 origines, avec repli CUT si pas d’ajustement.

Deux mots identiques à dates décalées ont un coût positif seulement dans le bras qui tient compte de l’heure. Les émissions closes ne changent pas avec l’extension d’un scan, ni les champs avec une mutation hors fenêtre. Ridge résiduel mensuel, 20 h d’embargo et 720 TRAIN minimum, [empreintes et métriques](metrics.json), deux replays privés exacts en 7,13 s ensemble à un thread.

```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/adaptalign_h1.py exotic695/a
```

Pas de réserve 2022–26, pas de prix/prévision par cas publiée ni d’intervention de marché.
