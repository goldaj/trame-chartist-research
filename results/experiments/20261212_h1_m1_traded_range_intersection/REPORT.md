# H1 — L’intersection des étendues réellement échangées ne bat pas CUT

**17 520 heures** MONITOR 2020–21, **26 278** TRAIN admissibles, mêmes cibles et paquet terminé au plus tard une minute avant l’origine. Les bornes sont le plus bas et le plus haut du bar M1 ; ce ne sont ni meilleures cotations ni preuve que tous les prix intermédiaires ont été échangés.

| Bras | Frontières / fenêtre | Précision équilibrée | Réparées / dégradées | Gain vs CUT, IC 95 % mensuel |
|---|---:|---:|---:|---:|
| CUT | — | 55,308 % | 0 / 0 | référence |
| Intersection des étendues | 9,616 | 54,911 % | 343 / 411 | [−0,674 ; −0,145] pp |
| Ancre fixe, mêmes étendues | 7,400 | 54,894 % | 232 / 304 | [−0,644 ; −0,204] pp |
| Étendues réfléchies autour du close | 16,611 | 54,965 % | 313 / 374 | [−0,634 ; −0,065] pp |
| Distances tournées de sept minutes | 14,157 | 54,976 % | 450 / 509 | [−0,661 ; −0,010] pp |

Le primaire fait un peu mieux que l’ancre fixe, mais moins bien que les deux témoins qui dérangent la géométrie des mèches, et **−0,397 point** sous CUT. Comme les densités de frontières diffèrent, ces contrôles n’isolent pas un effet pur d’orientation des mèches ; ce qui est net est l’absence de gain pour la recette publiée. Ne pas continuer à retoucher ces substituts de cotation dans le même lot. La vraie cote est une source différente, encore en qualification.

Reproduire : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python /chemin/check.py` depuis racine d’archives pré-2022, mêmes imports et empreintes que [le tube précédent](../20261212_h1_trade_tube_grammar/REPORT.md). [Protocole](PROTOCOL.md). Réserve fermée.
