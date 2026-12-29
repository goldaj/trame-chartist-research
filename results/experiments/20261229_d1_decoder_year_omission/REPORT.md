# J+1 — Dépendance des décodeurs à une année TRAIN

Le retrait d'une année entière plutôt que de jours échantillonnés à taille égale révèle une **instabilité supérieure**, sans avantage prédictif transportable. Dans les 23 013 couples origine/grammaire TEST (6 fenêtres,9 grammaires), 12 599 votes de comité non unanimes CHRON contre 8 175 MATCH. Les effectifs de votes diffèrent sur 9 873 couples ; CHRON-MAJ modifie 2 530 décisions par rapport à FULL, CHRON-UNAN 3 711. Le décodeur est donc sensible à la composition temporelle de TRAIN ; ce n'est pas une mesure d'erreur future ni preuve que l'unanimité détecte les bons cas.

[Protocole avant calcul](PROTOCOL.md), commit e35250dc095327910082264baca13256040503e6. [Parent](../20261229_d1_cal_envelope_screen/REPORT.md). 54/54 BA FULL exactes ; 8 249 fixtures de votes/masques, 116 préfixes, tailles égales pour 27 paires de sous-ensembles TRAIN et séparation des périodes. Le même masque par année est appliqué aux neuf grammaires. Deux replays JSON exacts, 3,776 s et 3,683 s, JS synchrone Dot. Pas d'accès à la réserve ni utilisation CAL pour sélectionner.

## 2020–21 · 731 jours, LAST 57,362 %

| Grammaire | CHRON non unanimes | MATCH non unanimes | FULL | CHRON-MAJ | MATCH-MAJ | CHRON-UNAN | MATCH-UNAN | Borne CHRON-MAJ vs MATCH-MAJ (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 731 | 0 | 57,362 | 57,362 | 57,362 | 57,362 | 57,362 | 0,000 |
| COUNT8 | 162 | 126 | 52,992 | 52,992 | 51,999 | 53,069 | 52,992 | -1,637 |
| LAG7 | 155 | 0 | 48,279 | 48,279 | 48,279 | 51,757 | 48,279 | 0,000 |
| CLOSELOC | 720 | 444 | 57,132 | 49,991 | 57,132 | 56,813 | 57,132 | -10,291 |
| BODY | 731 | 1 | 57,362 | 57,362 | 57,362 | 57,362 | 57,362 | 0,000 |
| GAP | 369 | 369 | 55,035 | 57,362 | 51,580 | 57,362 | 57,362 | 1,963 |
| WICK | 731 | 631 | 57,488 | 53,111 | 57,488 | 57,362 | 57,362 | -7,347 |
| ACTIVITY | 150 | 150 | 51,328 | 51,328 | 51,328 | 55,281 | 55,281 | 0,000 |
| RANGE | 173 | 173 | 49,370 | 53,454 | 49,370 | 53,454 | 53,454 | 1,540 |

- Le retrait chronologique déstabilise LAST sur 731/731 votes (deux vecteurs distincts parmi sept ajustements), mais le comité majoritaire rend exactement LAST, tout comme le repli d'unanimité ; MATCH ne connaît aucune divergence. BODY a 731 désaccords CHRON vs un seul MATCH, pourtant les cinq bras reproduisent toutes les directions LAST. Différence d'ajustement n'implique pas nouvelle décision.
- CLOSELOC : CHRON-MAJ 49,991 % vs FULL/MATCH 57,132 % ; 290 décisions modifiées. WICK 53,111 % vs FULL/MATCH 57,488 %, 222 décisions modifiées. La sensibilité doit servir de diagnostic, pas de signal. Le meilleur score global (57,488 %) est déjà FULL WICK et MATCH-MAJ identique, une seule réparation face à LAST, borne0.
- RANGE CHRON-MAJ 53,454 % vs MATCH/FULL 49,370 (borne +1,540 pp), mais sous LAST (−6,311 pp borne). Le témoin MATCH-UNAN reproduit exactement CHRON-UNAN. GAP CHRON-MAJ 57,362 est un retour à LAST, non un gain réplicable au-delà du témoin simple.
- LAG7 2016 CHRON-MAJ 50,632 % vs FULL/LAST/MATCH 46,932 (42 réparations,41 dommages, borne +0,338 pp, une fenêtre parmi les 108 variantes chronologiques). Ce cas ne transporte pas : CHRON-MAJ 2020–21 48,279 %. Les autres améliorations ponctuelles ne satisfont pas simultanément les trois bornes positives. Aucun résultat à 60 % ; l'échantillonnage MATCH n'a qu'une réalisation préfixée par année, pas un test de permutation universel. Pas de correction pour multiplicité ; ne pas retuner, ni choisir l'année à retirer selon les TEST.

**Comptage :** 270 scores TEST (54 FULL rejoués,216 comités), 486 ajustements de sous-ensembles et54 FULL ; les ajustements alimentent les 270 scores et ne sont pas ajoutés séparément au compteur. Deux replays ne créent pas un lot supplémentaire. Aucun poids, masque par date, prévision individuelle ou prix publié. Aucun résultat confirmatoire ou de rendement financier.
