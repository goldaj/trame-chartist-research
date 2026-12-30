# J1 · Rangs de localisation intra-bougie à jour de semaine apparié

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](results.json). Préenregistrement `5f307c29b837a76c4feb895ca5b2fe9c60b25542`. 12/12 BA témoins parent exactes. FNV source 8bc16902c74ab2e0, 81 fixtures (54 rotations distinctes), 116 préfixes, deux exécutions identiques 6,012 et 6,323 s environ, FNV sortie JSON compacte `4f931a4505a4ea8`. Six fenêtres historiques, 72 évaluations/rejeux dont 60 nouvelles.

**Même jour de semaine non confirmé.** LOC7 récent 54,441 % contre LAST 57,362 %, 81 réparations dont 72 classe 1 et 90 dommages dont 82 classe 0. Borne gain LAST −5,736 / COUNT −2,097 pt ; 350 décisions différentes du LOC1 mais borne −2,175 pt relative à ce témoin. WICK7 récent 56,127 %, 95R106D, bornes −4,829 LAST et −0,324 COUNT, 504 codes différents de LOC7 sur 731. Toutes les cellules TRAIN couvertes pour ces bras.

| Bras | 2015 | 2016 | 2017 | 2018 | 2019 | 2020–21 |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 44,059 | 46,932 | 53,403 | 55,632 | 48,995 | 57,362 |
| COUNT8 | 55,274 | 54,954 | 49,180 | 51,347 | 50,239 | 52,992 |
| LOC7 | 47,165 | 52,060 | 46,489 | 52,322 | 52,053 | 54,441 |
| LOC6 | 51,970 | 52,766 | 48,747 | 52,017 | 57,169 | 52,980 |
| LOC8 | 45,369 | 47,857 | 44,601 | 54,357 | 48,628 | 55,199 |
| LOC1 | 51,240 | 47,408 | 45,045 | 51,780 | 46,122 | 53,327 |
| BODY7 | 45,922 | 48,929 | 53,047 | 49,387 | 52,119 | 50,884 |
| BODY1 | 47,432 | 43,086 | 54,769 | 49,075 | 48,811 | 54,684 |
| WICK7 | 45,524 | 45,980 | 50,240 | 51,605 | 52,732 | 56,127 |
| WICK1 | 50,009 | 48,672 | 52,530 | 46,882 | 44,541 | 52,617 |
| LOC7-LAG7 | 47,964 | 48,022 | 54,018 | 50,604 | 47,584 | 47,672 |
| LOC7-ROT | 50,123 | 46,795 | 50,114 | 51,868 | 51,901 | 47,811 |

## Contrôles d'horloge

- **LOC6, témoin de mauvais appariement hebdomadaire**, meilleur 2019 57,169 %, bornes +2,359 LAST et +2,081 COUNT, mais −0,302 LOC7 et −0,656 rotation. Réparations 119 / dommages 91 contre LAST ; 207 codes différents LOC7, couverture duale 339/365. Le même bras descend à 52,980 % en 2020–21, borne LAST −8,782. Aucune confirmation du signal à sept jours.
- Plafond maximal 61,444 % pour **LOC7-LAG7**, 2019, mais réel 47,584 %, borne LAST −7,012. Support double 365/365. Le décalage d'une semaine donne donc un fort plafond rétrospectif avec mauvaise prévision réelle. À 2020–21, son plafond redescend à 57,362 %. Ne pas le promouvoir ou multiplier les variantes de seuil. Plafond récent maximal 58,296 % LOC8.
- 6/60 bornes positives LAST, une seule positive LAST+COUNT (LOC6 placebo), 0/60 BA ≥60. Les gains sont exploratoires. TWIN gelé 56,317 % descriptif seulement ; vecteurs appariés absents. Aucune réserve ni promotion. Aucune conclusion financière.
