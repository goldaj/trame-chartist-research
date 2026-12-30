# J+1 : centres arithmétique, géométrique et harmonique des intervalles OHLC

**Résultat négatif.** Changer de métrique du milieu de la bougie ne permet pas de franchir le plafond. La géométrie modifie peu de codes de clôture par rapport au centre arithmétique ; une partie des différences de décisions vient du refit des fréquences TRAIN, pas de nouveaux prix.

[Protocole préalable](PROTOCOL.md) · [Code](run.js) · [Agrégats](results.json) · [Parent](../20261230_d1_decimal_level_phase/REPORT.md). Préenregistrement `56ab73a5825af17a15b7b97a1c029fb93d2db747`, code relu à ce SHA avant calcul. 12/12 BA LAST/COUNT exactes ; 11 875 fixtures dont 926 distinctions, 116 préfixes ; deux exécutions V8 indépendantes identiques (6024/6319 ms, FNV64 `c8c96a1b8899631a`). 60 scores nouveaux dont témoins, 72 évaluations/rejeux.

| Bras 2020–21 | BA % | Borne gain LAST (pt) | Borne gain COUNT (pt) | Soutien TRAIN /731 | Plafond double soutien % |
|---|---:|---:|---:|---:|---:|
| LAST | 57,362 | — | — | — | — |
| COUNT8 | 52,992 | — | — | — | — |
| ARITH | 56,547 | -2,367 | -0,082 | 731 | 57,840 |
| GEOM | 56,571 | -2,246 | -0,135 | 731 | 57,614 |
| HARM | 56,721 | -2,039 | -0,003 | 731 | 57,914 |
| BAND | 56,470 | -2,522 | -0,252 | 728 | 57,840 |
| PREV-ARITH | 55,355 | -4,180 | -0,621 | 731 | 57,778 |
| PREV-GEOM | 55,230 | -4,304 | -0,851 | 731 | 57,778 |
| PREV-HARM | 55,404 | -4,185 | -0,721 | 731 | 57,702 |
| PREV-BAND | 55,355 | -4,180 | -0,621 | 722 | 57,702 |
| PREV-CROSS | 50,675 | -11,309 | -5,728 | 731 | 57,778 |
| BAND-LAG7 | 49,719 | -12,916 | -7,746 | 722 | 57,362 |

- Sur les 731 dates récentes, les comparaisons GEOM/HARM diffèrent du code ARITH respectivement 6/9 fois dans la bougie courante, 1/9 fois par rapport à la bougie de la veille. Les codes sont peu discriminants ; HARM est nominalement le meilleur (56,721 %) mais sa borne de gain par rapport à ARITH vaut −0,241 pt, LAST −2,039 pt et COUNT −0,003 pt. Les 41 modifications vs LAST sont entièrement opposées selon la classe : 20 réparations classe 1, 21 dommages classe 0. 
- En 2017, HARM atteint 54,864 %, contre ARITH 43,908 %, borne +5,393 pt par rapport à ARITH et +1,011 pt vs COUNT, mais −1,017 pt vs LAST. En 2015 PREV-CROSS et BAND-LAG7 sont positifs contre LAST, mais pas contre COUNT ; aucun des 60 scores n'a de borne positive contre les deux. 9/60 positives vs COUNT uniquement, 2/60 vs LAST uniquement. Le retard fait 49,719 % récemment et ne valide pas l'hypothèse.
- Meilleure BA observée 56,721 % ; meilleur plafond double soutien 58,123 % (2016 PREV-ARITH et PREV-CROSS) ; plafond récent max HARM 57,914 %. Les plafonds imposent un repli LAST hors double soutien, ce ne sont donc pas des bornes d'un modèle TRAIN-only qui décide également hors soutien CAL. Aucun score ni plafond à 60 %.

Aucune hypothèse de trajectoire intrabougie ou de stratégie financière ; les centres utilisent les mêmes extrêmes et la même clôture. Pas de retuning. Réserve 2022–2026 fermée.
