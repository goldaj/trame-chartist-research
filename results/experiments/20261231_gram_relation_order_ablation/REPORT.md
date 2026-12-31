# GRAM · Ordre des deux relations et multiensemble à couverture égale

Protocole avant calcul `09f0a74a8c5011b579c5f64a3f513b2f7392dfda`. 225 couples géométriques,25 codes bijectifs,116 préfixes,18/18 BA parent exactes. Deux relectures 2,132/2,148 secondes, agrégats identiques. Les 25 mots théoriques sont tous des objets syntaxiques, seulement 15–18 observés par lot.

| DEV | LAST | COUNT8 | JOINT | BAG | RECENT | OLDER | REV-JOINT | JOINT-MATCH | BAG-MATCH | support commun | b Δ MATCH pp |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44.059 | 55.274 | 45.337 | 45.820 | 44.905 | 50.356 | 45.337 | 45.886 | 45.886 | 266/365 | 0.000 |
| 2016 | 46.932 | 54.954 | 52.894 | 52.903 | 48.636 | 48.956 | 52.894 | 51.923 | 51.319 | 267/366 | -1.972 |
| 2017 | 53.403 | 49.180 | 46.707 | 44.942 | 49.872 | 48.887 | 46.707 | 48.398 | 48.398 | 255/365 | 0.000 |
| 2018 | 55.632 | 51.347 | 48.411 | 49.407 | 53.893 | 48.896 | 48.411 | 51.379 | 51.131 | 209/365 | -0.331 |
| 2019 | 48.995 | 50.239 | 47.298 | 49.510 | 50.428 | 46.582 | 47.298 | 47.282 | 47.781 | 237/365 | -1.604 |
| 2020 | 57.362 | 52.992 | 49.907 | 49.521 | 52.870 | 50.590 | 49.907 | 54.356 | 52.619 | 515/731 | -0.443 |

**L'ordre n'est pas suffisant pour débloquer le plafond.** Lot récent JOINT49,907 et BAG49,521 (70R64D, 134 décisions, borne −2,089pp). Sur le même ensemble de 515/731 origines soutenues dans TRAIN/CAL (et même repli ailleurs), JOINT-MATCH54,356 vs BAG-MATCH52,619 : 58R43D (17R23D non-hausses,41R20D hausses), borne −0,443pp. Gain ponctuel mais pas significatif et inférieur à LAST57,362. Le simple dernier symbole RECENT52,870 est également inférieur. En 2015 et 2017, MATCH exactement identiques ; aucun des six lots ne donne une borne strictement positive pour ordre vs multiensemble sur support commun. REV-JOINT exactement JOINT, uniquement renumérotation, à ne pas traiter comme témoin destructeur. Les champs oracle dans metrics désignent le plafond par code sous son propre support TRAIN/CAL, non celui du bras MATCH imposant l'intersection ; ne pas créditer un plafond spécifique au masque commun à partir de ces chiffres.

Sur 36 autres évaluations/rejeux, 5 bornes positives LAST, 0 COUNT, 0 conjointes, 0 BA≥60 %. Les 6 REV sont alias. Aucun candidat promu, aucun accès à la réserve. Rejeu `node check.js <CSV borné 2012–2021>` (empreinte intégrée, ne jamais inclure les lignes réservées).
