# J+1 : feedback des fréquences locales et des marges de classes

**Résultat négatif.** À soutien identique, la rétroaction améliore parfois une tête gelée faible, mais aucune variante ne bat simultanément cette tête, LAST et COUNT8 de manière robuste.

[Protocole avant calcul](PROTOCOL.md) · [Code](run.js) · [Agrégats](results.json) · [Parent](../20261230_d1_boundary_amplitude_online_feedback/REPORT.md)

Contrôles : 288/288 objets parent identiques ; 19 683 fixtures,116 préfixes,120 perturbations de labels parent et 60 contrôles supplémentaires de préfixe et perturbation de labels, plus concordance des votes sur chaque observation à support commun. Deux exécutions V8, 35861 et 36207 ms, identiques ; FNV-1a 64 bits du JSON complet f6a287e72228e9c2. 144 scores additionnels (dont 36 témoins gelés à support commun).

## 2020–21

| Partition | Mode | Composante actualisée | Support commun /731 | BA | Borne vs gel apparié (pt) | vs LAST | vs COUNT |
|---|---|---|---:|---:|---:|---:|---:|
| END-AMP | EXPAND | FROZEN-MATCH | 731 | 51,442 % | 0,000 | -9,533 | -4,651 |
| END-AMP | EXPAND | CELL-ONLY | 731 | 53,743 % | -0,192 | -6,269 | -2,707 |
| END-AMP | EXPAND | BASE-ONLY | 731 | 51,442 % | 0,000 | -9,533 | -4,651 |
| END-AMP | EXPAND | FULL-MATCH | 731 | 54,365 % | 0,270 | -5,531 | -1,999 |
| MID-AMP | EXPAND | FROZEN-MATCH | 731 | 50,023 % | 0,000 | -11,389 | -6,629 |
| MID-AMP | EXPAND | CELL-ONLY | 731 | 52,215 % | -0,886 | -7,677 | -4,167 |
| MID-AMP | EXPAND | BASE-ONLY | 731 | 52,766 % | 0,375 | -7,458 | -3,829 |
| MID-AMP | EXPAND | FULL-MATCH | 731 | 52,984 % | 0,479 | -7,105 | -3,391 |
| FLUX-AMPMAG | EXPAND | FROZEN-MATCH | 729 | 51,025 % | 0,000 | -11,141 | -6,636 |
| FLUX-AMPMAG | EXPAND | CELL-ONLY | 729 | 53,338 % | -0,603 | -7,210 | -3,664 |
| FLUX-AMPMAG | EXPAND | BASE-ONLY | 729 | 51,546 % | -0,151 | -10,818 | -6,258 |
| FLUX-AMPMAG | EXPAND | FULL-MATCH | 729 | 53,109 % | -0,988 | -7,405 | -3,968 |
| END-AMP | ROLL180 | FROZEN-MATCH | 624 | 52,297 % | 0,000 | -8,004 | -4,045 |
| END-AMP | ROLL180 | CELL-ONLY | 624 | 52,842 % | -2,691 | -6,996 | -3,505 |
| END-AMP | ROLL180 | BASE-ONLY | 624 | 51,916 % | -3,656 | -8,095 | -4,696 |
| END-AMP | ROLL180 | FULL-MATCH | 624 | 53,994 % | -2,020 | -5,448 | -2,457 |
| MID-AMP | ROLL180 | FROZEN-MATCH | 711 | 49,946 % | 0,000 | -11,371 | -6,592 |
| MID-AMP | ROLL180 | CELL-ONLY | 711 | 54,583 % | 0,972 | -4,588 | -1,606 |
| MID-AMP | ROLL180 | BASE-ONLY | 711 | 50,911 % | -3,167 | -9,864 | -6,451 |
| MID-AMP | ROLL180 | FULL-MATCH | 711 | 54,077 % | 0,180 | -5,427 | -2,532 |
| FLUX-AMPMAG | ROLL180 | FROZEN-MATCH | 374 | 52,505 % | 0,000 | -7,940 | -4,290 |
| FLUX-AMPMAG | ROLL180 | CELL-ONLY | 374 | 52,520 % | -3,133 | -6,997 | -4,034 |
| FLUX-AMPMAG | ROLL180 | BASE-ONLY | 374 | 52,585 % | -2,248 | -7,195 | -4,205 |
| FLUX-AMPMAG | ROLL180 | FULL-MATCH | 374 | 53,771 % | -1,847 | -5,609 | -2,736 |

## Interprétation

- MID-AMP roulant actualisation des seuls numérateurs (CELL-ONLY) : 54,583 % contre gel apparié 49,946 %, 193 réparations /160 dégradations (classe0 90/70, classe1 103/90), borne +0,972 pt. Reste sous LAST (57,362 %, borne −4,588 pt) et COUNT (−1,606 pt). FULL-MATCH 54,077 %, borne +0,180 vs gel.
- MID-AMP EXPAND BASE-ONLY : 52,766 % contre 50,023 %, borne +0,375 ; 76 réparations classe 0, 69 dégradations classe 1, aucun changement dans l'autre sens. Une partie du gain est donc un déplacement de seuil global, pas une découverte robuste de motifs individuels.
- END-AMP EXPAND FULL-MATCH 54,365 %, borne +0,270 contre 51,442 % ; CELL-ONLY 53,743 %, borne −0,192. BASE-ONLY est réplication du gel sur les 731 dates. La correction globale et les fréquences locales ne sont pas indépendantes dans ce contraste.
- Sur 108 variantes non gelées, 13 bornes positives contre leur témoin, deux contre LAST et COUNT (END-AMP 2019 EXPAND, BASE-ONLY 54,843 %, FULL-MATCH 55,841 %, mais bornes −3,121 / −2,600 contre leur gel). Zéro contre les trois, 0/144 ≥60 %. Aucun résultat sur la réserve.
- La taille de fenêtre affecte les pseudo-comptes, donc la séparation n'est pas une attribution causale parfaite. Ces règles ne sont pas des probabilités calibrées. Ne pas choisir une variante à partir de la table test ; aucune promotion. Chercher une information nouvelle sous soutien fixe avant de retenter les mécanismes de feedback.

Comptage : 288 rejeux +144 règles/témoins =432 évaluations/rejeux ; 108 contrastes adaptatifs et 36 témoins.
