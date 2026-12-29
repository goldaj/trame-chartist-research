# Transport H+1 des excursions et rentrées J+1

[Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/29ab02e5109de200668659910fc4c4d6ad9ea8d3) · [Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 50/50 BA parent exactes, 20 nouvelles, **70 évaluations/rejeux**. 16 SHA, 26825 fixtures, 364 préfixes et deux reprises identiques (1,504/1,490 s, SHA-256 `c34b8cd6a39baf7d3b6373780cea8b52306517c3dd00808f8992280004b94c67`). Deux fenêtres horaires disjointes de 1 335 cas, TRAIN 4 215, CAL 4 416 non utilisée pour fit. Aucune réserve.

## Résultat

OUT-MASK, OUT-CLOSE et REENTRY-MASK donnent exactement les **mêmes vecteurs** dans les deux fenêtres (55,122 % puis 57,319 %, contre LAST 54,954 % et 57,019 %). La sortie est fréquente : 1 059 puis 1 049 origines ; rentrée 553 puis 545 ; les deux bords sont dépassés dans 139 puis 138 cas. Malgré la variété des codes, 15 vecteurs distincts parmi 35. WIDTH, OVERLAP et DOM-LAG7 égalent LAST dans les deux fenêtres. EXTENT-DOM récent 57,424 % répare 71 cas de classe 1 et dégrade 68 cas de classe 0, aucune autre réparation/dégradation, borne −0,919 point. Le témoin DOM-LAG1 atteint 57,887 % dans la seconde fenêtre (108R classe1/100D classe0, borne −0,764 LAST, −0,775 COUNT), mais seulement 53,989 % dans la première ; borne absolue récente 55,551 %. **0/20 bornes positives LAST, 0/20 bornes absolues ≥60 %.**

| Bras | Août–sept. BA % | Nov.–déc. BA % | b95 récent vs LAST |
|---|---:|---:|---:|
| EXTREME-PAIR | 55,272 | 56,940 | -1,250 |
| OUT-MASK | 55,122 | 57,319 | -0,783 |
| OUT-CLOSE | 55,122 | 57,319 | -0,783 |
| REENTRY-MASK | 55,122 | 57,319 | -0,783 |
| EXTENT-DOM | 54,499 | 57,424 | -0,919 |
| WIDTH | 54,954 | 57,019 | 0,000 |
| OVERLAP | 54,954 | 57,019 | 0,000 |
| DOM-CLOSE | 54,839 | 57,098 | -0,144 |
| DOM-LAG1 | 53,989 | 57,887 | -0,764 |
| DOM-LAG7 | 54,954 | 57,019 | 0,000 |

## Limites

[Le résultat J1](../20261229_d1_range_excursion_reentry/REPORT.md) présentait l'asymétrie inverse sur EXTENT-DOM récent (54 réparations classe 0, 87 dommages classe 1, aucun autre). Le résultat H1 ne reproduit pas cette orientation : aucune indication de transport robuste, fenêtres et unités différentes. Les 878/857 codes DOM-CLOSE différents du lag1 et 855/843 du lag7 n'impliquent pas autant de décisions changées. La classe horaire est celle de la prochaine clôture ; aucune séquence de franchissement inférée à partir des extrêmes. Pas de nouveau choix de retard ni de promotion.
