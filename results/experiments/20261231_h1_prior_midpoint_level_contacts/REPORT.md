# H+1 · Les contacts aux niveaux médians ne dépassent pas les clôtures

[Protocole](PROTOCOL.md) et [code](check.py) gelés avant calcul, commit `22d2cf5eb650898880f28a940c5394b81dd83682`. 16 archives Bitstamp H1 vérifiées, 20 évaluations/rejeux (8/8 parents exacts, 12 autres fenêtres/bras dont six témoins), 945 géométries, 6 561 fixtures, 364 préfixes ; 2 exécutions identiques (1,666 et 1,603 s), SHA-256 `a46008b0a347fd2018b332e6266a0d592d4d2650db2732186ce15433e2d287de`.

| Pli (1 335 cas) | LAST | COUNT8 | SIGNED | ABS | MID-BODY | CLOSE-BODY | MID-RANGE | CLOSE-RANGE | MID-WICK | CLOSE-WICK |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 54,954 | 55,268 | 54,954 | 54,954 | 54,954 | 54,954 | 54,954 | 54,954 | 54,788 | 54,510 |
| 2019NovDec | 57,019 | 57,022 | 57,019 | 57,019 | 57,019 | 57,019 | 57,019 | 57,019 | 57,150 | 57,568 |

Les huit bras/fenêtres BODY et RANGE reproduisent **exactement LAST** malgré les distinctions de code synthétiques (2 653/925 pour BODY/RANGE, 2 709 WICK). Le décodeur ne crée donc aucune décision utile à partir de ces contacts. MID-WICK passe de 54,788 à 57,150 %, contre LAST54,954→57,019. Les 17 réparations/21 dégâts puis22R21D face à LAST sont entièrement séparés par classe (réparations hausse, dégâts non-hausse). Borne de différence −0,949/−0,620 pp LAST, −1,287/−0,614 COUNT8. Le témoin CLOSE-WICK fait 54,510 et 57,568 % (13R6D récent, borne −0,038 pp contre LAST), et le vrai niveau médian ne le dépasse pas sur les deux périodes (bornes −0,336/−1,236). Même l'oracle à double soutien des mèches ne dépasse pas 57,978 % (témoin clôtures récent) ; soutien complet 1 335 cas.

0/12 borne positive LAST ou COUNT8, 0/6 réel contre témoin, aucun ≥60 % (BA ni plafond). Aucun transport de l'effet, aucun ajustement post-hoc du nombre de niveaux ou du seuil. Comme en J+1, distinguer la géométrie des contacts, l'ordre intrabougie inconnu et la direction décodée. Témoins locaux non CUT par origine ; aucun usage financier, aucune ouverture de réserve. [Agrégats](metrics.json).
