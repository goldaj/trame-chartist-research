# H+1 · Amplitude et feedback à état initial identique

[Protocole](PROTOCOL.md) fixé à `127f995eb1af3a4bb2ca1083748707c657191451`; [code](check.py), [agrégats](metrics.json). 16 scores (8 politiques ×2 fenêtres), 16 SHA,364 préfixes des caractéristiques; chaque politique vérifie égalité des 25 premières probabilités avec troncature et invariance de première prévision à l'étiquette courante modifiée. Les quatre couples gel/online démarrent à probabilités égales. Deux exécutions 1,275/1,165s identiques SHA256 `836a70e57569b0996c721508f8ef898042556ee63762a357b1ad3e422f7c9ee9`. BA direction fixe exactement parent 54,954% et57,019%.

| Bras | Brier août–sept | Brier nov–déc | Token conjoint août–sept % | Token conjoint nov–déc % |
|---|---:|---:|---:|---:|
| FREQ-FROZEN | 0.167804 | 0.166819 | 14.532 | 17.079 |
| FREQ-ONLINE | 0.167151 | 0.165520 | 14.532 | 17.079 |
| CTX-FROZEN | 0.164330 | 0.158975 | 16.030 | 16.854 |
| CTX-ONLINE | 0.163771 | 0.158431 | 16.030 | 16.854 |
| FREQ-ROLL720 | 0.163471 | 0.161132 | 16.554 | 17.528 |
| CTX-ROLL720 | 0.160898 | 0.157339 | 16.479 | 16.554 |
| FREQ-ROLL720-FROZEN | 0.176211 | 0.180027 | 15.281 | 13.408 |
| CTX-ROLL720-FROZEN | 0.174284 | 0.177783 | 17.004 | 17.453 |

**Actualiser après chaque réponse améliore les distributions d'amplitude à état initial identique**, pas la décision du sens. CTX-ONLINE .164330→.163771 (gain .000559, borne .000391), .158975→.158431 (gain .000544, borne .000346) : −.34% et−.34% en relatif, taux agrégé d'exactitude du token conjoint inchangé. À mémoire roulante720, CTX .174284→.160898 (−7,68%, borne .008456), .177783→.157339 (−11,50%, borne .015408), mais token conjoint passe 17,004→16,479% puis17,453→16,554%. Les 8/8 gains Brier de feedback au même état sont positifs en borne. Le contexte roulant récent donne le meilleur Brier .157339 contre .161132 fréquence roulante (comparaison ponctuelle seulement), mais token exact inférieur à la fréquence roulante 17,528%. FREQ/CTX ONLINE initialisé sur toutes observations antérieures améliore la calibration sans changer les taux d'exactitude agrégés d'amplitude (identité des argmax par origine non affirmée). Effet de gel obsolète en 720 est un facteur : 2 fenêtres historiques et pause temporelle avant DEV ; ne pas assimiler à résultat actuel ou indépendance. La métrique utilisateur du prochain token exact peut ne pas suivre la perte probabiliste. Aucun changement de CUT, aucun gain directionnel prétendu, réserve fermée.
