# Grammaire relative des sept phases — BTC J+1

[Protocole](PROTOCOL.md) gelé au commit 74309b799d1db76ed389875aa050317e54d19a24. Partition exacte des 28 signes précédents, phases p=0..6 par indices i+1−7*j+p, j=1..4. Le signe RELp de 7*c[p]−total compare la phase à la moyenne des sept ; EXT0 désigne un min ou max strict, ties intérieurs. 78 125 comptes synthétiques exhaustifs, 185 signatures (compte phase0, total, REL0, EXT0), invariance du complément/rotation vérifiée, 116 préfixes, deux replays identiques, FNV entrée vérifié. 18/18 BA et différences vs LAST identiques aux trois bras communs de la récurrence J1 précédente, pas de nouveau choix TRAIN. 60 évaluations.

| Cibles | N | LAST | COUNT8 | P7 | COUNT28 | REL0 | REL6 | REL3 | JOINT0 | EXT0 | REL0-INV |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 44,059 | 55,274 | 49,509 | 54,876 | 54,197 | 47,513 | 44,292 | 51,770 | 43,659 | 54,197 |
| 2016 | 366 | 46,932 | 54,954 | 51,630 | 48,361 | 48,617 | 48,214 | 47,518 | 52,280 | 48,773 | 48,617 |
| 2017 | 365 | 53,403 | 49,180 | 48,459 | 50,870 | 44,265 | 46,125 | 52,710 | 48,873 | 50,705 | 44,265 |
| 2018 | 365 | 55,632 | 51,347 | 45,903 | 48,106 | 48,817 | 48,025 | 42,165 | 48,079 | 54,804 | 48,817 |
| 2019 | 365 | 48,995 | 50,239 | 55,524 | 58,784 | 51,205 | 47,618 | 54,995 | 56,125 | 48,835 | 51,205 |
| 2020–21 | 731 | 57,362 | 52,992 | 54,692 | 54,215 | 54,551 | 49,505 | 53,787 | 50,078 | 57,540 | 54,551 |

- 2015 REL0 54,197 vs LAST44,059 (+10,138 pp ; borne +4,483), vs P7 borne +0,558, vs REL6 +1,159, vs REL3 +5,461 ; mais inférieur à COUNT8 et COUNT28. 
- 2019 COUNT28 58,784 (131 réparations/95 dégradations ; borne +2,319 vs LAST, +4,561 vs COUNT8, −1,885 vs P7) ; 2020/21 54,215 sous LAST. JOINT0 56,125 (borne +0,263 vs LAST, +0,569 vs COUNT8), mais −7,495 vs COUNT28 ; récent seulement 50,078.
- 2020/21 EXT0 57,540 contre LAST57,362 (25 réparations/23 dégradations, borne −1,355) : bornes positives vs les cinq autres témoins COUNT8 +1,380, P7 +0,626, COUNT28 +0,215, REL6 +4,664, REL3 +0,281. Le gain vs LAST est descriptif seulement ; EXT0 est sous LAST en 2017/18/19. REGLE inchangée, pas de promotion.
- REL0 et inverse sont des relabels exactement identiques. Les codes REL0/REL6 et REL0/REL3 diffèrent sur 414/399 des 731 origines récentes, sans gain robuste. Réduire les phases ou les décaler ne peut être considéré comme un signal nouveau sans comparaison au compte global.

Aucune amélioration transportée, aucun 60 % confirmé. Exécution `node run.js <CSV borné>`. Réserve fermée, références gelées non appariées, aucune donnée brute, décision individuelle ni conclusion financière.
