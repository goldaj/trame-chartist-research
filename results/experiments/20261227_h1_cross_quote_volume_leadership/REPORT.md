# H+1 · Désaccord de volume relatif BTC/USD et BTC/EUR
27 décembre 2026. **Pas de gain établi du nouveau token face au témoin avec EUR.** [Protocole avant fit](https://github.com/goldaj/trame-chartist-research/blob/9e306c5f182397d6d7befc1fa649b2fc3b070891/results/experiments/20261227_h1_cross_quote_volume_leadership/PROTOCOL.md), [runner](run.py), [agrégats et SHA-256](metrics.json).

Douze JSON natifs Bitstamp H1 BTC/USD et BTC/EUR Jan–Juin 2018, hashes et timestamps vérifiés. TRAIN T1 2127, DEV T2 2151, 1093 non-hausses/1058 hausses. Aucun volume nul exclu après chauffe. Empreinte dates:labels SHA256 DEV 3ea732516b34e26d66b293b97adfe68d5b9a4a75dba09ec9b78381b890c45735. Protocole précisé avant calcul pour 32 h de chauffe (retard EUR t−2). Deux sorties identiques Python/NumPy cloud un fil, fixtures invariance échelle et futur PASS. EUR retardé d'une heure ; volumes base asset, pas flux d'agression ni FX effectif. Périmètre antérieurement exploré, pas nouvelle validation.

| Bras | BA % | Avril % | Mai % | Juin % | Δ BASE pts | Borne basse pts |
|---|---:|---:|---:|---:|---:|---:|
| BASE | 53.232 | 52.143 | 54.163 | 53.246 | 0.000 | 0.000 |
| EUR | 54.574 | 52.995 | 55.824 | 54.692 | 1.341 | 0.040 |
| REL | 54.533 | 52.704 | 55.970 | 54.702 | 1.300 | -0.017 |
| SIGN | 54.635 | 53.008 | 55.918 | 54.771 | 1.403 | -0.023 |
| LAG | 52.725 | 51.643 | 54.430 | 51.956 | -0.507 | -2.208 |
| USDVOL | 54.321 | 53.292 | 56.477 | 52.957 | 1.088 | -0.252 |

**SIGN** 54,635 % vs EUR 54,574 % (+0,061 pt, borne -0,965, 88 réparations / 86 dégradations). Par rapport au décalage LAG, +1,910 pt, borne descriptive +0,272, 254 réparations/210 dégradations ; mais le témoin LAG se dégrade lui-même. Contre USDVOL +0,314 pt borne -0,693. Le simple ajout d'EUR donne +1,341 pt contre BASE, borne +0,040 pt exploratoire. Aucun effet nouveau isolé sur le token signé, aucune promotion. Ne pas retuner, ni confondre différence d'activité et flux monétaire. CUT 55,308 % sur dates 2020/21 distinctes, aucun dépassement apparié. Pas de réserve 2022–26.

Reproduction : `python run.py RACINE_USD RACINE_EUR` (JSON mensuels relatifs aux hashes épinglés). Aucun prix brut, poids, prévision par cas ni ordre.
