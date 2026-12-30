# H1 · Rang de localisation de clôture à horloge appariée

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). Préenregistrement `8477f48cba0093d9130fbe74e5380785fd28e806`. 16/16 SHA sources vérifiés, 81 fixtures (54 rotations distinctes), 364 préfixes, deux exécutions identiques 3,226 s et 3,006 s, SHA-256 sortie `f37cce8b452a8599b17b26bdbe2d46cf091228b485b3dfda073aaed5ea11f592`. 4/4 BA témoins parent exactes (sortie locale parent SHA `44599bc452555770e4c461f454f6fc3160ab52d96a4218f8f4170f403a4bbc5b`). 4 215 TRAIN, 4 416 CAL, deux fenêtres 1 335.

**Les vingt évaluations nouvelles reproduisent exactement les décisions du LAST ajusté.** Les cellules ont pourtant le double support sur 1 335/1 335 origines partout. L'absence de bascule n'est donc pas causée par les replis. Le rang de position de clôture à même heure UTC est différent du témoin contigu sur 707 puis 701 origines, mais aucune décision n'en profite. Les contrôles à 23/25 heures, corps, mèches, retard et rotation expliquent autant de décisions. Le plafond rétrospectif est au mieux 56,354 % (LOC25 première fenêtre) et 57,868 % (LOC24 seconde), sous 60 même avec réponse connue et information discrète figée.

| Bras | BA août–sept | BA nov–déc | Plafond dual août–sept | Plafond dual nov–déc | Codes distincts vs LOC24 |
|---|---:|---:|---:|---:|---:|
| LAST | 54,954 | 57,019 | — | — | — / — |
| COUNT8 | 55,268 | 57,022 | — | — | — / — |
| LOC24 | 54,954 | 57,019 | 55,170 | 57,868 | 0 / 0 |
| LOC23 | 54,954 | 57,019 | 55,444 | 57,564 | 751 / 761 |
| LOC25 | 54,954 | 57,019 | 56,354 | 57,315 | 768 / 723 |
| LOC1 | 54,954 | 57,019 | 55,373 | 57,592 | 707 / 701 |
| BODY24 | 54,954 | 57,019 | 55,321 | 57,775 | 997 / 991 |
| BODY1 | 54,954 | 57,019 | 55,843 | 57,447 | 1015 / 991 |
| WICK24 | 54,954 | 57,019 | 55,327 | 57,019 | 848 / 855 |
| WICK1 | 54,954 | 57,019 | 54,954 | 57,019 | 867 / 881 |
| LOC24-LAG7 | 54,954 | 57,019 | 55,006 | 57,247 | 1018 / 997 |
| LOC24-ROT | 54,954 | 57,019 | 55,272 | 57,103 | 1335 / 1334 |

0/20 bornes positives LAST et COUNT, 0/20 BA ≥60 %. Toutes les réparations/dommages sont nuls. COUNT8 : 55,268/57,022 %, légèrement au-dessus du LAST 54,954/57,019 %, bornes des nouveaux vs COUNT −0,632/−0,157 pt. L'horloge de même heure ne fournit pas de nouvelle décision dans ce décodeur, ce qui ne démontre pas l'absence de tout signal horaire. Ne pas retuner. CUT gelé 55,308 % descriptif, vecteurs par origine indisponibles. Aucune réserve ni promotion, aucune conclusion financière. 24 évaluations/rejeux, 20 nouvelles, un lot.
