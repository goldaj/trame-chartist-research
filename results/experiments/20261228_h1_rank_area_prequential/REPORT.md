# Feedback horaire sur aire orientée prix-activité

[Protocole avant calcul](PROTOCOL.md), commit 40895ea0ad1477564a24ebe1391b9e260f17a1f6. Parent : f702ba82857bc22a6630154c0af5865957c661e8. 16 fichiers SHA exacts, 8 754 origines TRAIN 2018, deux fenêtres 1 458 origines août–septembre / novembre–décembre 2019. 56 évaluations/replays : 7 clés × 4 modes × 2 fenêtres, 14/14 BA fixes reproduites, 896 recomptages des comptes et 40 880 vérifications de préfixe (réponses futures inversées). Lissage identique, mises à jour seulement après révélation de la vraie cible, reset aux frontières. La fenêtre « 720 » est le nombre des observations disponibles, pas 720 heures continues entre périodes disjointes. Aucune réserve 2022–26, aucune donnée par origine publiée ; CUT 55,308 % descriptif seulement.

| Fenêtre | Clé | Mode | BA % | Borne vs fixe propre (pp) | Borne vs LAST global (pp) | Bascules vs fixe propre |
|---|---|---|---:|---:|---:|---:|
| 2019AugSep | LAST | FIXED | 54.853 | 0.000 | 0.000 | 0 |
| 2019AugSep | LAST | CUMUL | 54.853 | 0.000 | 0.000 | 0 |
| 2019AugSep | LAST | RECENT-FIXED | 54.853 | 0.000 | 0.000 | 0 |
| 2019AugSep | LAST | RECENT-ROLL | 54.853 | 0.000 | 0.000 | 0 |
| 2019AugSep | COUNT-LAST | FIXED | 54.853 | 0.000 | 0.000 | 0 |
| 2019AugSep | COUNT-LAST | CUMUL | 54.853 | 0.000 | 0.000 | 0 |
| 2019AugSep | COUNT-LAST | RECENT-FIXED | 54.853 | 0.000 | 0.000 | 0 |
| 2019AugSep | COUNT-LAST | RECENT-ROLL | 52.112 | -4.060 | -4.060 | 134 |
| 2019AugSep | ASSOC | FIXED | 54.853 | 0.000 | 0.000 | 0 |
| 2019AugSep | ASSOC | CUMUL | 54.853 | 0.000 | 0.000 | 0 |
| 2019AugSep | ASSOC | RECENT-FIXED | 53.091 | 0.000 | -3.668 | 0 |
| 2019AugSep | ASSOC | RECENT-ROLL | 51.716 | -3.076 | -4.542 | 333 |
| 2019AugSep | AREA | FIXED | 54.853 | 0.000 | 0.000 | 0 |
| 2019AugSep | AREA | CUMUL | 54.853 | 0.000 | 0.000 | 0 |
| 2019AugSep | AREA | RECENT-FIXED | 54.853 | 0.000 | 0.000 | 0 |
| 2019AugSep | AREA | RECENT-ROLL | 53.143 | -3.129 | -3.129 | 80 |
| 2019AugSep | ABS-AREA | FIXED | 54.853 | 0.000 | 0.000 | 0 |
| 2019AugSep | ABS-AREA | CUMUL | 54.853 | 0.000 | 0.000 | 0 |
| 2019AugSep | ABS-AREA | RECENT-FIXED | 54.853 | 0.000 | 0.000 | 0 |
| 2019AugSep | ABS-AREA | RECENT-ROLL | 52.040 | -4.494 | -4.494 | 171 |
| 2019AugSep | ASSOC-AREA | FIXED | 55.124 | 0.000 | -0.078 | 0 |
| 2019AugSep | ASSOC-AREA | CUMUL | 55.124 | 0.000 | -0.078 | 0 |
| 2019AugSep | ASSOC-AREA | RECENT-FIXED | 51.950 | 0.000 | -5.003 | 0 |
| 2019AugSep | ASSOC-AREA | RECENT-ROLL | 49.707 | -4.419 | -7.099 | 454 |
| 2019AugSep | AREA-LAG | FIXED | 54.853 | 0.000 | 0.000 | 0 |
| 2019AugSep | AREA-LAG | CUMUL | 54.853 | 0.000 | 0.000 | 0 |
| 2019AugSep | AREA-LAG | RECENT-FIXED | 54.853 | 0.000 | 0.000 | 0 |
| 2019AugSep | AREA-LAG | RECENT-ROLL | 53.022 | -3.087 | -3.087 | 144 |
| 2019NovDec | LAST | FIXED | 57.207 | 0.000 | 0.000 | 0 |
| 2019NovDec | LAST | CUMUL | 57.207 | 0.000 | 0.000 | 0 |
| 2019NovDec | LAST | RECENT-FIXED | 57.207 | 0.000 | 0.000 | 0 |
| 2019NovDec | LAST | RECENT-ROLL | 57.207 | 0.000 | 0.000 | 0 |
| 2019NovDec | COUNT-LAST | FIXED | 57.207 | 0.000 | 0.000 | 0 |
| 2019NovDec | COUNT-LAST | CUMUL | 57.207 | 0.000 | 0.000 | 0 |
| 2019NovDec | COUNT-LAST | RECENT-FIXED | 57.207 | 0.000 | 0.000 | 0 |
| 2019NovDec | COUNT-LAST | RECENT-ROLL | 56.535 | -1.117 | -1.117 | 22 |
| 2019NovDec | ASSOC | FIXED | 57.207 | 0.000 | 0.000 | 0 |
| 2019NovDec | ASSOC | CUMUL | 57.207 | 0.000 | 0.000 | 0 |
| 2019NovDec | ASSOC | RECENT-FIXED | 54.299 | 0.000 | -4.291 | 0 |
| 2019NovDec | ASSOC | RECENT-ROLL | 56.492 | 0.970 | -1.597 | 206 |
| 2019NovDec | AREA | FIXED | 57.207 | 0.000 | 0.000 | 0 |
| 2019NovDec | AREA | CUMUL | 57.207 | 0.000 | 0.000 | 0 |
| 2019NovDec | AREA | RECENT-FIXED | 57.207 | 0.000 | 0.000 | 0 |
| 2019NovDec | AREA | RECENT-ROLL | 56.935 | -0.611 | -0.611 | 4 |
| 2019NovDec | ABS-AREA | FIXED | 57.207 | 0.000 | 0.000 | 0 |
| 2019NovDec | ABS-AREA | CUMUL | 57.207 | 0.000 | 0.000 | 0 |
| 2019NovDec | ABS-AREA | RECENT-FIXED | 57.207 | 0.000 | 0.000 | 0 |
| 2019NovDec | ABS-AREA | RECENT-ROLL | 57.121 | -0.699 | -0.699 | 35 |
| 2019NovDec | ASSOC-AREA | FIXED | 56.998 | 0.000 | -0.684 | 0 |
| 2019NovDec | ASSOC-AREA | CUMUL | 56.998 | 0.000 | -0.684 | 0 |
| 2019NovDec | ASSOC-AREA | RECENT-FIXED | 52.840 | 0.000 | -6.257 | 0 |
| 2019NovDec | ASSOC-AREA | RECENT-ROLL | 55.763 | 0.865 | -2.740 | 368 |
| 2019NovDec | AREA-LAG | FIXED | 57.207 | 0.000 | 0.000 | 0 |
| 2019NovDec | AREA-LAG | CUMUL | 57.207 | 0.000 | 0.000 | 0 |
| 2019NovDec | AREA-LAG | RECENT-FIXED | 57.207 | 0.000 | 0.000 | 0 |
| 2019NovDec | AREA-LAG | RECENT-ROLL | 56.917 | -0.942 | -0.942 | 30 |

## Interprétation

Le feedback cumulatif change les probabilités mais aucune décision sur les 14 paires clé/fenêtre. Le stock TRAIN domine les nouveaux exemples. Le glissement de la mémoire rend les décisions mobiles, mais les comparaisons à fenêtre identique ne dépendent pas de la taille initiale : en novembre–décembre ASSOC 56,492 % vs 54,299 % pour son témoin court, borne +0,970 pp, et ASSOC-AREA 55,763 % vs 52,840 %, borne +0,865. Les deux restent sous LAST 57,207 % et ne se transportent pas sur août–septembre. Le modèle long fixe ne cède jamais sa référence causale au feedback. Les variations ne justifient pas de choisir le meilleur mode a posteriori.

**Aucune promotion.** Poursuivre les grammaires à information distincte plutôt que multiplier les calendriers de réentraînement de cette même représentation. Les deux horizons restent en-deçà de l'objectif confirmé à 60 %. Code et agrégats, pas de signal par origine.
