# Appartenance réciproque des clôtures aux deux plages H+1

**Verdict : pas de transport indépendant.** Protocole dc4405d47c691bf9cdcc6d7cf591050114067100. Seize SHA vérifiés, 1 225 fixtures, 8/10 codes réalisables, 168 disjonctions et 56 doubles sorties avec recouvrement. 8 734 TRAIN 2018 ; 1 438 + 1 438 DEV 2019, indices contigus. 16 évaluations, deux sorties identiques (SHA agrégat 203f92087587676ef6b66565b6d4b48b9a623c49c67e2f86f8f99d5344f59238).

| Fenêtre | LAST | FWD | BACK | COUNT | JOINT | JOINT-SEP | LAG-JOINT | OWNLOC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 55.015 % | 55.015 % | 55.015 % | 55.015 % | 54.994 % | 54.994 % | 55.160 % | 55.015 % |
| 2019NovDec | 56.893 % | 56.893 % | 56.893 % | 56.893 % | 57.012 % | 57.012 % | 56.201 % | 56.893 % |

### Lecture
- 2019 août–septembre : FWD548/BACK67/doubles41, 533 discordants, SEP0 ; JOINT 54,994 % vs LAST 55,015 %, 4R/4H, borne −0,360 pp. Novembre–décembre FWD541/BACK89/doubles46, 538 discordants et SEP0 ; JOINT57,012 % vs LAST56,893 %, 13R/11H, borne −0,435. FWD/BACK/COUNT/OWNLOC reproduisent LAST sur toutes les origines. LAG-JOINT fait55,160/56,201 %, bornes négatives.
- Deux états SEP supplémentaires apparaissent en TRAIN H1 (10 support contre 8), mais aucun en DEV ; JOINT-SEP et JOINT ont les mêmes décisions (0 bascule) dans les deux DEV malgré différences de NLL. Ce n'est pas une identité universelle.
- FWD réduit la NLL descriptive récente 0,683715→0,679868, mais 0 décision changée. La faible information de représentation n'est pas le gain demandé. Aucune trajectoire ou heure de franchissement imputée.
- CUT gelé 55,308 % sur autre période, non appariable. Aucun 60 % confirmé, réserve fermée, pas de promotion.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). Python et NumPy, un CPU ; aucune donnée/prédiction par origine publiée.
