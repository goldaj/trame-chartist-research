# D1 · Le différentiel Nasdaq / Russell ne bat pas TWIN

Protocole préalable 7cdb6522020443ef87c06242774b58f9b82ec4d2. 1 071 jours TRAIN 2017–19, 725 MONITOR 2020–21 appariés et 5 replis sur 730. Contrôle UTC minuit passé. Les transitions couvrant plus d'une séance de VIX sont exclues ; deux horloges conservatrices distinctes. Les coefficients des résidus VXN et RVX sont gelés sur TRAIN. Réserve intacte ; aucun prix ni aucune prédiction par date publiée.

| Précision équilibrée, repli inclus | Horloge 1 | Horloge +1 séance |
|---|---:|---:|
| TWIN gelé | 56,403 % | 56,403 % |
| Marge TWIN recalibrée | 50,397 % | 50,397 % |
| + âge de la séance | 50,265 % | 50,163 % |
| + VIX | 50,692 % | 50,641 % |
| + différentiel résiduel Nasdaq/Russell | 50,667 % | 50,264 % |

Au premier minuit : 129 corrections, 152 erreurs créées. Brier 0,246598 contre 0,246766 TWIN, mais précision directionnelle nettement inférieure ; la recalibration seule explique déjà la majorité de la chute. Effet incrémental vs VIX seul : −0,025 point (blocs mensuels percentiles 5–95 : [−0,339 ; +0,257]), et −0,377 point avec retard ([-1,186 ; +0,434]). Ceci réfute ce décodage, pas toute forme de différentiel des actifs. Préférer un futur test gardant les sorties TWIN intactes hors d’un petit masque et isolant la politique de décision ; aucune optimisation rétrospective.
