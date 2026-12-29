# Récence d'extrema sur la marche binaire J+1

29 décembre 2026 ; [protocole](PROTOCOL.md) gelé au commit b5d08a2a19940b44b4fee9e85106cf53bcea68c9. Deux replays V8 identiques, hash FNV-1a source vérifié, 3632 origines avant la réserve, 256 mots exhaustifs, 117 préfixes. 60 évaluations (12 témoins, 48 autres). Sur les 256 mots, 150 ont au moins un extrême répété et 88 changent d'ordre ou de classe d'âge au renversement. Dix triplets ordre/âge/ties réalisables sur 27 nominaux ; les alphabets individuels conservent le lissage fixé. L'égalité d'ordre est impossible sur une marche non constante : min et max distincts. Invariants complément et identité de marche renversée vérifiés.

BA en pourcentage, écarts/bornes appariés en points. Les [agrégats complets](metrics.json) incluent les flips (mêmes labels et jours).

## 2015–2015 (365 tests, 710 TRAIN)

53/365 mots changent de code d'ordre contre le renversé ; 124 changent de code ordre+âge. Route COUNT active sur 223 jours.

| Bras | BA | Borne vs LAST | Borne vs COUNT | Borne vs REV | R/D vs LAST |
|---|---:|---:|---:|---:|---:|
| LAST | 44,059 | 0,000 | -17,382 | -14,142 | 0/0 |
| COUNT8 | 55,274 | 4,540 | 0,000 | -1,516 | 139/100 |
| EXTREME-ORDER | 47,662 | -0,264 | -13,419 | -8,228 | 41/30 |
| EXTREME-REVERSE | 51,056 | 0,400 | -9,487 | 0,000 | 103/77 |
| EXTREME-AGE | 47,330 | -0,755 | -13,724 | -8,676 | 41/31 |
| EXTREME-AGE-REV | 49,340 | 0,320 | -10,385 | -5,864 | 60/43 |
| EXTREME-TIES | 46,717 | -1,194 | -14,425 | -10,609 | 46/37 |
| EXTREME-COUNT | 53,082 | 2,352 | -4,475 | -4,622 | 119/87 |
| EXTREME-PREV | 47,811 | -0,234 | -12,563 | -8,022 | 50/39 |
| ORDER-ROUTER | 50,024 | 0,812 | -9,250 | -8,052 | 83/62 |

## 2016–2016 (366 tests, 1075 TRAIN)

50/366 mots changent de code d'ordre contre le renversé ; 103 changent de code ordre+âge. Route COUNT active sur 230 jours.

| Bras | BA | Borne vs LAST | Borne vs COUNT | Borne vs REV | R/D vs LAST |
|---|---:|---:|---:|---:|---:|
| LAST | 46,932 | 0,000 | -13,006 | -3,467 | 0/0 |
| COUNT8 | 54,954 | 2,702 | 0,000 | 1,520 | 118/94 |
| EXTREME-ORDER | 51,694 | 0,376 | -8,131 | 0,111 | 78/58 |
| EXTREME-REVERSE | 48,214 | -1,326 | -12,115 | 0,000 | 30/35 |
| EXTREME-AGE | 49,405 | -0,631 | -10,322 | -1,298 | 30/30 |
| EXTREME-AGE-REV | 50,137 | 0,607 | -10,291 | 0,691 | 36/35 |
| EXTREME-TIES | 47,885 | -2,695 | -13,262 | -2,855 | 43/48 |
| EXTREME-COUNT | 54,515 | 1,850 | -2,490 | 0,479 | 104/77 |
| EXTREME-PREV | 49,185 | -1,393 | -10,824 | -0,458 | 36/39 |
| ORDER-ROUTER | 50,559 | -0,094 | -7,511 | -2,075 | 56/47 |

## 2017–2017 (365 tests, 1440 TRAIN)

45/365 mots changent de code d'ordre contre le renversé ; 104 changent de code ordre+âge. Route COUNT active sur 238 jours.

| Bras | BA | Borne vs LAST | Borne vs COUNT | Borne vs REV | R/D vs LAST |
|---|---:|---:|---:|---:|---:|
| LAST | 46,597 | 0,000 | -7,243 | -9,533 | 0/0 |
| COUNT8 | 49,180 | -3,029 | 0,000 | -7,144 | 86/65 |
| EXTREME-ORDER | 54,004 | 0,716 | -2,103 | -2,290 | 143/95 |
| EXTREME-REVERSE | 51,161 | -1,005 | -2,821 | 0,000 | 150/119 |
| EXTREME-AGE | 52,038 | -1,518 | -4,545 | -4,453 | 133/94 |
| EXTREME-AGE-REV | 52,144 | -0,101 | -1,738 | -0,656 | 144/112 |
| EXTREME-TIES | 50,749 | -2,029 | -5,508 | -5,599 | 113/74 |
| EXTREME-COUNT | 49,180 | -3,029 | 0,000 | -7,144 | 86/65 |
| EXTREME-PREV | 53,666 | 1,401 | -1,464 | -1,532 | 130/83 |
| ORDER-ROUTER | 48,888 | -3,124 | -3,082 | -6,716 | 72/49 |

## 2018–2018 (365 tests, 1806 TRAIN)

57/365 mots changent de code d'ordre contre le renversé ; 128 changent de code ordre+âge. Route COUNT active sur 217 jours.

| Bras | BA | Borne vs LAST | Borne vs COUNT | Borne vs REV | R/D vs LAST |
|---|---:|---:|---:|---:|---:|
| LAST | 55,632 | 0,000 | 0,961 | 1,911 | 0/0 |
| COUNT8 | 51,347 | -7,594 | 0,000 | -2,390 | 40/55 |
| EXTREME-ORDER | 45,402 | -15,054 | -11,637 | -7,862 | 90/127 |
| EXTREME-REVERSE | 49,022 | -11,634 | -7,309 | 0,000 | 83/107 |
| EXTREME-AGE | 46,756 | -13,695 | -9,812 | -7,137 | 91/123 |
| EXTREME-AGE-REV | 48,548 | -12,628 | -8,312 | -2,807 | 75/101 |
| EXTREME-TIES | 46,956 | -13,441 | -10,093 | -7,242 | 47/79 |
| EXTREME-COUNT | 51,347 | -7,594 | 0,000 | -2,390 | 40/55 |
| EXTREME-PREV | 46,219 | -13,701 | -9,682 | -4,721 | 66/100 |
| ORDER-ROUTER | 50,915 | -7,436 | -3,791 | -3,850 | 20/37 |

## 2019–2019 (365 tests, 2171 TRAIN)

57/365 mots changent de code d'ordre contre le renversé ; 117 changent de code ordre+âge. Route COUNT active sur 226 jours.

| Bras | BA | Borne vs LAST | Borne vs COUNT | Borne vs REV | R/D vs LAST |
|---|---:|---:|---:|---:|---:|
| LAST | 48,995 | 0,000 | -7,324 | -9,332 | 0/0 |
| COUNT8 | 50,239 | -5,216 | 0,000 | -7,147 | 116/113 |
| EXTREME-ORDER | 52,019 | -2,355 | -3,606 | -4,461 | 75/64 |
| EXTREME-REVERSE | 53,448 | -1,235 | -1,689 | 0,000 | 92/76 |
| EXTREME-AGE | 51,970 | -2,308 | -3,803 | -5,161 | 72/61 |
| EXTREME-AGE-REV | 53,265 | -1,487 | -1,986 | -1,862 | 95/80 |
| EXTREME-TIES | 54,131 | -1,463 | -0,174 | -2,900 | 108/89 |
| EXTREME-COUNT | 48,362 | -6,899 | -4,194 | -9,880 | 99/102 |
| EXTREME-PREV | 52,834 | -1,623 | -2,828 | -2,814 | 95/81 |
| ORDER-ROUTER | 48,047 | -5,366 | -6,477 | -11,052 | 59/63 |

## 2020–2021 (731 tests, 2536 TRAIN)

142/731 mots changent de code d'ordre contre le renversé ; 256 changent de code ordre+âge. Route COUNT active sur 452 jours.

| Bras | BA | Borne vs LAST | Borne vs COUNT | Borne vs REV | R/D vs LAST |
|---|---:|---:|---:|---:|---:|
| LAST | 57,362 | 0,000 | 1,056 | 3,586 | 0/0 |
| COUNT8 | 52,992 | -7,871 | 0,000 | -0,165 | 99/133 |
| EXTREME-ORDER | 46,962 | -14,925 | -9,772 | -5,519 | 193/259 |
| EXTREME-REVERSE | 49,517 | -12,110 | -7,222 | 0,000 | 166/214 |
| EXTREME-AGE | 47,014 | -14,945 | -9,707 | -5,373 | 197/262 |
| EXTREME-AGE-REV | 51,953 | -8,826 | -4,133 | 0,366 | 112/133 |
| EXTREME-TIES | 49,609 | -11,814 | -6,427 | -3,317 | 157/207 |
| EXTREME-COUNT | 53,939 | -7,513 | -0,761 | 0,069 | 140/161 |
| EXTREME-PREV | 48,892 | -12,658 | -8,069 | -2,185 | 149/201 |
| ORDER-ROUTER | 54,567 | -5,657 | -0,127 | 1,398 | 71/87 |

## Conclusion

2017 ORDER 54,004 % vs LAST 46,597 %, borne +0,716 pp mais −2,103 vs COUNT8 et −2,290 vs REVERSE. EXTREME-PREV 53,666 % : avantage descriptif du témoin retardé, pas de signal isolé par l'ordre courant. En 2020–21, ORDER 46,962 % vs LAST 57,362 %, 193 réparations pour 259 dommages, borne −14,925 pp ; REVERSE 49,517 ; AGE-REV 51,953. ORDER-ROUTER 54,567 % avec 71 réparations/87 dommages, borne −5,657 vs LAST malgré gain contre REVERSE. EXTREME-COUNT est exactement COUNT8 sur 2017 et 2018 mais pas 2020–21 (53,939 %). Aucun nouveau bras ne valide des bornes positives contre LAST, COUNT et REVERSE sur les fenêtres anciennes et récentes. Le contenu n'est pas le problème unique : les positions sont effectivement différentes, l'orientation apprise ne transporte pas. Les fenêtres sont exploratoires et les comparaisons multiples non corrigées. Pas de promotion, réserve 2022–26 fermée. TWIN 56,317 % descriptif seulement ; pas de vecteurs appariés.

Reproduction : `node run.js <CSV Bitstamp strict 2012–2021>` ; le source épinglé est contrôlé par FNV-1a. 2 replays indépendants déterministes sur moteur JS V8, sans consommation de Codex/Work. Ni prix ni poids ni sorties par origine publiés.
