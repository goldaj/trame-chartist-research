# H+1 — Horloge des enveloppes 24h

**Résultat négatif.** La localisation temporelle des extrema à l'échelle de bougies horaires sur 24h ne donne pas une correction directionnelle stable. Pas de preuve de disponibilité intrabougie ou indépendance des deux périodes de 2019 déjà observées. Réserve fermée. [Protocole](PREREGISTRATION.md) fixé avant exécution.

|Fenêtre|Règle|BA %|Borne abs. %|Borne Δ LAST pts|Borne Δ COUNT pts|Borne Δ REV pts|Borne Δ LAG24 pts|R|D|Inédits TRAIN|
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|2019AugSep|ENV-AGE|54,882|52,749|-0,214|-0,755|0,000|-0,146|0|1|0|
|2019AugSep|ENV-MID|54,954|52,848|0,000|-0,632|0,000|0,000|0|0|0|
|2019AugSep|ENV-JOINT|54,923|52,719|-0,917|-1,318|-0,828|-0,868|26|29|0|
|2019AugSep|ENV-WIDTH|54,954|52,848|0,000|-0,632|0,000|0,000|0|0|0|
|2019AugSep|ENV-AGEWIDTH|54,882|52,749|-0,214|-0,755|0,000|-0,146|0|1|1|
|2019AugSep|ENV-REV|54,882|52,749|-0,214|-0,755|0,000|-0,146|0|1|0|
|2019AugSep|ENV-LAG24|54,882|52,692|-0,215|-0,721|-0,146|0,000|0|1|0|
|2019AugSep|ENV-MIDOLD|54,954|52,848|0,000|-0,632|0,000|0,000|0|0|0|
|2019NovDec|ENV-AGE|56,953|54,624|-0,283|-0,347|0,000|-0,229|3|4|0|
|2019NovDec|ENV-MID|57,019|54,691|0,000|-0,157|-0,157|-0,091|0|0|0|
|2019NovDec|ENV-JOINT|55,588|53,454|-2,264|-2,248|-2,219|-2,120|16|36|0|
|2019NovDec|ENV-WIDTH|57,019|54,691|0,000|-0,157|-0,157|-0,091|0|0|0|
|2019NovDec|ENV-AGEWIDTH|56,953|54,624|-0,283|-0,347|0,000|-0,229|3|4|5|
|2019NovDec|ENV-REV|56,953|54,624|-0,283|-0,347|0,000|-0,229|3|4|0|
|2019NovDec|ENV-LAG24|56,880|54,522|-0,412|-0,445|-0,440|0,000|3|5|0|
|2019NovDec|ENV-MIDOLD|57,019|54,691|0,000|-0,157|-0,157|-0,091|0|0|0|

## Analyse
- LAST 54,954/57,019 %, COUNT8 55,268/57,022 %. MID, WIDTH et MIDOLD sont exactement LAST dans les deux fenêtres. AGE, AGEWIDTH et REV sont identiques en décisions entre eux, avec 0R1D puis 3R4D, malgré 1334/1316 codes AGE différents du renversement sur 1335 et 726/739 du retard. Les codes MID diffèrent de MIDOLD 337/351 fois sans bascule de décision.
- JOINT: 54,923 % puis 55,588 %, 26R29D puis 16R36D. Bornes négatives contre LAST/COUNT/REV/LAG24. Les 16 bras sont à moins de 60 % et aucun n'a de borne positive LAST. AGEWIDTH a 1 puis 5 tokens inédits en TRAIN. Ni l'ordre ni la largeur ne sont un signal reconnu ici.
- Ce résultat ne réfute pas d'autres horizons, représentations ou données d'ordres. La simple recombinaison d'un même OHLC a une limite empirique dans ces essais.

## Contrôles
16 SHA, 166/166 BA parents identiques, 16 nouveaux scores = 182. 729 mots synthétiques, dont 304 où le renversement ne se réduit pas à l'inversion à cause des ties ; 364 préfixes. La fixture initiale utilisait une ouverture différente du haut sur une bougie artificielle ; corrigée en bougies constantes positives valides, mêmes résultats. Trois replays du fichier complet aux 10,698/10,808/10,901 s, SHA256 `2eee9b7edf0e8822de29467794e32971fef29f6f7a2d0ea593927d23e0f8afeb`, octets identiques. [Code](run.py) · [Métriques](metrics.json). Aucun cours brut ou prédiction individuelle publié.
