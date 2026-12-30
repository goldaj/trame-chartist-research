# H1 · transport natif de la flèche binaire des tétragrammes

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](aggregates.json) · [Test J1](../20261230_d1_tetragram_boundary_arrow/REPORT.md).

**Conclusion négative nette.** Les 16 nouveaux scores sont des alias exacts de LAST, sur 2 670 heures. Aucun gain vs LAST/COUNT8 et aucune BA ≥60 %. 4/4 BA des témoins reproduites, 20 scores avec rejeux. Toutes les cellules effectivement utilisées ont support dual 1 335/1 335 par fenêtre ; les décisions inchangées ne sont pas un effet du repli.

| Fenêtre | n | LAST | COUNT8 | A4 | B4 | ARROW4 | BOUND3 | JOINT | ROT | REV | LAG7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 1335 | 54,954 | 55,268 | 54,954 | 54,954 | 54,954 | 54,954 | 54,954 | 54,954 | 54,954 | 54,954 |
| 2019NovDec | 1335 | 57,019 | 57,022 | 57,019 | 57,019 | 57,019 | 57,019 | 57,019 | 57,019 | 57,019 | 57,019 |

- ARROW4 distingue 761/733 codes de BOUND3 et JOINT 1 316/1 317 (différence de taille d'alphabet comprise), mais zéro changement de prévision. Il ne faut pas assimiler cette différence de token à une information exploitable. 
- Les plafonds libres et duals d'ARROW4 sont 55,185/57,019 %, contre LAST 54,954/57,019 %. JOINT plafonne 55,373/57,619 %, et le plafond du témoin de frontière égale LAST sur les deux fenêtres. Aucun oracle soutenu de ces alphabets statiques ne peut atteindre 60 %. 
- COUNT8 55,268/57,022 % ; les bornes comparatives vs COUNT8 sont −0,632/−0,157 point pour chacun des huit candidats. Le très petit écart récent correspond à une réparation et une dégradation contre COUNT8, pas à une différence avec LAST.
- La distinction du bord établie sur les mots synthétiques n'implique pas que le bit futur soit accessible. Par rapport au test J1 (ARROW4 meilleur que BOUND3 mais sous LAST), ce transport horaire ne produit même pas une décision différente. Ne pas retuner.

## Reproduction
16 SHA-256 des fichiers 2018–19, 4 096 mots binaires exhaustifs et vérification indépendante des comptes, contre-exemple de frontière, 364 préfixes recalculés, 4/4 BA parent. Deux exécutions sur un CPU, 2,654 et 2,537 s, agrégats identiques SHA-256 `e0e41a973bc6ae880d381e4ffb88214dc7dd942052401f6fbd69a10096c91d79`.
`python run.py JAN_JUN_2018 JUL_SEP_2018 OCT_DEC_2018 FOUR_MONTHS_2019`

Réserve fermée, aucun prix, poids ou résultat individuel publié. Aucun PnL ni ordre. Aucun modèle promu.
