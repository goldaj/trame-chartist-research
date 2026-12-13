# VALID — le calendrier n’explique pas l’écart entre heures plus et moins actives

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [Strates H1 originales](../20261213_h1_early_active_minute_strata/REPORT.md)

**Avant 2017**, comparer 31–50 à 51–60 minutes négociées dans la dernière heure close. Apparier les poids par année, jour UTC de semaine, tranche de 4h de l'origine et classe. Le poids commun est de **3 177 non-hausses et 3 437 hausses** par groupe, après exclusion des cellules avec moins de cinq observations d'un côté.

| CUT | 31–50 min actives | 51–60 min actives | Écart |
|---|---:|---:|---:|
| Brut | 57,788 % | 55,710 % | +2,078 pts |
| Calendrier apparié | 57,883 % | 55,785 % | +2,098 pts |
| Apparié, sans cibles de prix plat | 57,858 % | 55,863 % | +1,996 pt |

RANGS donne **55,446 % contre 54,620 %** après appariement. Les heures actives restent plus difficiles dans ce lot même si on contrôle ces facteurs : le contraste ne se résume ni aux heures/jours du calendrier, ni aux prix plats. Ce diagnostic ne prouve pas une causalité et ne fixe pas le score 2017–21 ; l'appariement par classe vraie ne s'utilise pas au moment d'une décision. Aucun ajustement ou seuil nouveau, deux replays exacts, aucune réserve.