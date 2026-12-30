# Chiralité des triplets ordinaux J+1

**Aucun gain validé.** 48 nouvelles évaluations, 12/12 BA parent reproduites. 5/48 bornes positives contre LAST (uniquement 2015–2016, dont 2 témoins temporels), 0/48 contre COUNT8, 0/48 BA ≥60 %. Trois aliases LAST. PARITY-REV est exactement PARITY pour chacune des six fenêtres, en accord avec l'identité de renversement du temps ; ce témoin n'est donc pas indépendant.

## Protocole

[Préenregistrement](PREREGISTRATION.md). Six triplets glissants sur huit rendements ppm signés clos, sans inférence d'ordre intrabougie. La parité du rang compare le signe de trois différences ; des égalités excluent le triplet. MID compte maxima centraux moins minima centraux, MONO suites strictement montantes moins descendantes, COUPLE somme de la parité multipliée par le signe de la troisième lettre ; JOINT parité et milieu. Les sommes sont codées ± et nul séparé de l'absence de triplet strict. Le signe brut final ancre les codes ; LAST est une décision ajustée. ROT tourne le mot, REV inverse son ordre, LAG7 vieillit le mot. Même corpus pré-2022, TRAIN et CAL suivis des six fenêtres d'évaluation. Support réel TRAIN ≥5 par classe, repli LAST ; plafond rétrospectif libre et sous support TRAIN/CAL. Bootstrap circulaire 30 jours, 1 000 reprises, quantile inférieur unilatéral 5 %, sans correction de multiplicité.

78125 mots exhaustifs (5^7), comparaison indépendante par inversion ordinale, invariance affine croissante des trois statistiques ordinales, identités du renversement, 116 tests préfixe. COUPLE utilise le signe des valeurs et n'est pas revendiqué invariant à la translation. Deux exécutions V8 5.618s et 5.847s exactes, FNV-1a 64 fb33504dc0719dd du JSON compact. [Code](run.js) et [agrégats](results.json), sans observations unitaires. Réserve 2022–2026 fermée.

## Diagnostic

- Le maximum libre du JOINT en 2016 atteint 60,980 %, mais 340/366 dates satisfont le double support, plafond 59,936 % (le plus haut de tous les candidats soutenus). BA réalisée 49,771 % contre COUNT8 54,954 %, malgré faible borne positive de +0,133 point contre LAST (46,932 %). Un oracle mono-cellule n'est pas un sélecteur causal.
- BTC récent PARITY 54,208 % contre LAST 57,362 %, 187R/200D (classe0 58R/120D ; classe1 129R/80D), b−7,516 LAST et−2,357 COUNT8, pourtant 731/731 soutenues et aucune cellule inédite. PARITY-REV codes différents sur 542 dates, décisions strictement identiques.
- JOINT récent 55,496 % (153R/162D), b−5,855 LAST/−1,023 COUNT ; 647 dates doublement soutenues ; plafond 57,491 %. Le gain vs témoin retardé est descriptivement positif (b+0,395) mais celui vs rotation ne l'est pas (b−0,122), et aucun des deux ne permet de battre le repli. La dissymétrie existe dans les tokens, pas dans leur utilité confirmée.

Pas de promotion ni de recherche de seuil a posteriori. Retenir la distinction entre relabel exact d'une grammaire et témoin réellement différent.

| Fenêtre | Code | BA % | b LAST pt | b COUNT8 pt | TRAIN / dual | R/D | Libre % | Dual % |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | LAST | 44,059 | — | — | —/— | — | — | — |
| 2015 | COUNT8 | 55,274 | — | — | —/— | — | — | — |
| 2015 | PARITY | 47,785 | -0,714 | -12,335 | 365/365 | 82/66 | 56,539 | 56,539 |
| 2015 | MID | 44,059 | 0,000 | -17,382 | 365/365 | 0/0 | 55,941 | 55,941 |
| 2015 | MONO | 48,397 | +0,854 | -12,860 | 365/365 | 66/50 | 56,027 | 56,027 |
| 2015 | COUPLE | 48,630 | -0,407 | -11,348 | 365/365 | 79/62 | 56,371 | 56,371 |
| 2015 | JOINT | 45,689 | -2,580 | -14,966 | 351/339 | 57/50 | 58,948 | 55,989 |
| 2015 | PARITY-ROT | 47,083 | -0,633 | -14,071 | 365/365 | 76/65 | 55,941 | 55,941 |
| 2015 | PARITY-REV | 47,785 | -0,714 | -12,335 | 365/365 | 82/66 | 56,539 | 56,539 |
| 2015 | PARITY-LAG7 | 45,988 | +0,005 | -15,708 | 365/365 | 20/12 | 56,353 | 56,353 |
| 2016 | LAST | 46,932 | — | — | —/— | — | — | — |
| 2016 | COUNT8 | 54,954 | — | — | —/— | — | — | — |
| 2016 | PARITY | 44,112 | -5,392 | -16,460 | 366/366 | 12/28 | 55,916 | 55,916 |
| 2016 | MID | 46,932 | 0,000 | -13,006 | 366/366 | 0/0 | 54,057 | 54,057 |
| 2016 | MONO | 46,593 | -2,233 | -13,627 | 366/366 | 19/27 | 54,826 | 54,826 |
| 2016 | COUPLE | 51,081 | +1,057 | -8,729 | 366/366 | 33/27 | 56,484 | 56,484 |
| 2016 | JOINT | 49,771 | +0,133 | -10,183 | 366/340 | 31/26 | 60,980 | 59,936 |
| 2016 | PARITY-ROT | 50,522 | +0,224 | -9,820 | 366/366 | 32/28 | 54,341 | 54,341 |
| 2016 | PARITY-REV | 44,112 | -5,392 | -16,460 | 366/366 | 12/28 | 55,916 | 55,916 |
| 2016 | PARITY-LAG7 | 46,932 | 0,000 | -13,006 | 366/366 | 0/0 | 56,163 | 56,163 |
| 2017 | LAST | 53,403 | — | — | —/— | — | — | — |
| 2017 | COUNT8 | 49,180 | — | — | —/— | — | — | — |
| 2017 | PARITY | 50,607 | -7,027 | -4,255 | 365/365 | 47/61 | 53,712 | 53,712 |
| 2017 | MID | 53,590 | -3,973 | -0,587 | 365/350 | 67/55 | 57,562 | 57,515 |
| 2017 | MONO | 44,557 | -13,734 | -9,270 | 365/365 | 45/75 | 56,315 | 56,315 |
| 2017 | COUPLE | 47,934 | -9,718 | -6,701 | 365/365 | 43/70 | 55,290 | 55,290 |
| 2017 | JOINT | 49,469 | -7,942 | -4,317 | 365/289 | 52/77 | 59,959 | 55,981 |
| 2017 | PARITY-ROT | 50,343 | -8,066 | -3,087 | 365/365 | 74/105 | 54,046 | 54,046 |
| 2017 | PARITY-REV | 50,607 | -7,027 | -4,255 | 365/365 | 47/61 | 53,712 | 53,712 |
| 2017 | PARITY-LAG7 | 53,174 | -4,576 | -3,058 | 365/365 | 91/85 | 55,463 | 55,463 |
| 2018 | LAST | 55,632 | — | — | —/— | — | — | — |
| 2018 | COUNT8 | 51,347 | — | — | —/— | — | — | — |
| 2018 | PARITY | 48,317 | -12,273 | -7,191 | 365/365 | 99/125 | 55,632 | 55,632 |
| 2018 | MID | 50,915 | -9,131 | -5,202 | 365/365 | 86/103 | 55,632 | 55,632 |
| 2018 | MONO | 46,540 | -15,085 | -10,168 | 365/365 | 122/155 | 55,632 | 55,632 |
| 2018 | COUPLE | 50,071 | -12,348 | -6,767 | 365/365 | 82/103 | 55,879 | 55,879 |
| 2018 | JOINT | 46,719 | -12,742 | -9,064 | 365/326 | 58/91 | 58,309 | 58,309 |
| 2018 | PARITY-ROT | 53,723 | -5,349 | -1,168 | 365/365 | 63/71 | 55,668 | 55,668 |
| 2018 | PARITY-REV | 48,317 | -12,273 | -7,191 | 365/365 | 99/125 | 55,632 | 55,632 |
| 2018 | PARITY-LAG7 | 47,088 | -12,368 | -9,094 | 365/365 | 73/104 | 58,536 | 58,536 |
| 2019 | LAST | 48,995 | — | — | —/— | — | — | — |
| 2019 | COUNT8 | 50,239 | — | — | —/— | — | — | — |
| 2019 | PARITY | 47,399 | -5,977 | -7,991 | 365/365 | 74/80 | 52,714 | 52,714 |
| 2019 | MID | 49,261 | -7,459 | -7,105 | 365/346 | 100/99 | 57,520 | 57,520 |
| 2019 | MONO | 47,748 | -6,333 | -6,829 | 365/365 | 62/67 | 54,631 | 54,631 |
| 2019 | COUPLE | 45,904 | -7,817 | -9,662 | 365/365 | 47/58 | 55,971 | 55,971 |
| 2019 | JOINT | 46,950 | -8,320 | -8,199 | 365/302 | 90/98 | 58,716 | 58,484 |
| 2019 | PARITY-ROT | 48,197 | -4,674 | -6,730 | 365/365 | 76/79 | 53,179 | 53,179 |
| 2019 | PARITY-REV | 47,399 | -5,977 | -7,991 | 365/365 | 74/80 | 52,714 | 52,714 |
| 2019 | PARITY-LAG7 | 53,364 | -0,180 | -2,216 | 365/365 | 62/47 | 56,768 | 56,768 |
| 2020–21 | LAST | 57,362 | — | — | —/— | — | — | — |
| 2020–21 | COUNT8 | 52,992 | — | — | —/— | — | — | — |
| 2020–21 | PARITY | 54,208 | -7,516 | -2,357 | 731/731 | 187/200 | 58,207 | 58,207 |
| 2020–21 | MID | 50,749 | -10,396 | -6,218 | 731/731 | 154/200 | 57,362 | 57,362 |
| 2020–21 | MONO | 53,332 | -7,381 | -3,595 | 731/731 | 92/119 | 57,362 | 57,362 |
| 2020–21 | COUPLE | 54,050 | -6,710 | -1,748 | 731/731 | 119/144 | 57,472 | 57,472 |
| 2020–21 | JOINT | 55,496 | -5,855 | -1,023 | 731/647 | 153/162 | 58,597 | 57,491 |
| 2020–21 | PARITY-ROT | 52,351 | -9,511 | -4,352 | 731/731 | 179/206 | 57,362 | 57,362 |
| 2020–21 | PARITY-REV | 54,208 | -7,516 | -2,357 | 731/731 | 187/200 | 58,207 | 58,207 |
| 2020–21 | PARITY-LAG7 | 50,967 | -9,487 | -5,460 | 731/731 | 90/137 | 57,362 | 57,362 |
