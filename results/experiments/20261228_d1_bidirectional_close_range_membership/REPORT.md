# Appartenance réciproque des clôtures aux deux plages — J+1

**Verdict : signal de rupture asymétrique et saturé, aucun apport transporté.** Protocole avant fit 43aaa44705de2c3809b13de72b1d8c04b26e1113. FNV échéance et grille vérifiés, 1 225 fixtures, 8 codes JOINT et 10 JOINT-SEP réalisables au lieu des 16 nominaux. Sur ces fixtures 168 disjonctions impliquent deux sorties ; 56 doubles sorties restent compatibles avec un recouvrement. 48 évaluations sur six fenêtres préfixées ; deux replays de la même implémentation identiques.

| Fenêtre | LAST | FWD | BACK | COUNT | JOINT | JOINT-SEP | LAG-JOINT | OWNLOC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015–2015 (365) | 44.059 % | 48.143 % | 44.341 % | 47.860 % | 48.143 % | 48.143 % | 45.999 % | 42.615 % |
| 2016–2016 (366) | 46.932 % | 45.247 % | 49.606 % | 45.723 % | 45.247 % | 45.247 % | 52.179 % | 52.720 % |
| 2017–2017 (365) | 46.597 % | 48.113 % | 46.597 % | 48.344 % | 48.344 % | 48.344 % | 46.491 % | 45.185 % |
| 2018–2018 (365) | 44.368 % | 50.562 % | 46.282 % | 51.379 % | 51.647 % | 51.647 % | 49.075 % | 51.991 % |
| 2019–2019 (365) | 51.005 % | 48.948 % | 51.005 % | 49.214 % | 49.231 % | 49.231 % | 49.623 % | 51.854 % |
| 2020–2021 (731) | 57.362 % | 53.695 % | 57.362 % | 49.263 % | 49.263 % | 49.263 % | 57.062 % | 57.025 % |

### Lecture
- 2020/21 : 334 sorties FWD, 5 BACK, 5 doubles sorties, **0 disjonction** ; 329 drapeaux discordants. La disjonction n'apparaît dans aucune des six fenêtres, et dans aucune cellule TRAIN supplémentaire par rapport à JOINT. JOINT-SEP a exactement les mêmes décisions que JOINT sur 2 557 cas, malgré les états théoriques supplémentaires. Sur ces données ce champ ne sera pas un nouveau mécanisme de sélection.
- 2018 JOINT 51,647 % vs LAST 44,368 %, 112R/85H, borne +3,153 pp ; vs FWD +0,275 pp et BACK +0,870 pp, mais vs COUNT borne 0. Le faible LAST est la direction inversée sur ce TRAIN, non une nouvelle référence.
- 2020/21 JOINT 49,263 % vs LAST 57,362 %, 176R/235H borne −13,098 pp, exact COUNT ; FWD 53,695 %. BACK reproduit LAST sans décision changée. LAG-JOINT 57,062 %, 2R/4H, borne −0,843 pp. Aucune amélioration récente. On ne déduit ni trajectoire intrabougie, ni ordre de franchissement depuis OHLC.
- Les scores TWIN gelés ne sont pas appariables. Aucun 60 % confirmé, réserve 2022–26 fermée, pas de promotion.

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). Rejouer sur seules lignes 1–3654 de la source D1 épinglée, aucun prix ou décision individuelle publié.
