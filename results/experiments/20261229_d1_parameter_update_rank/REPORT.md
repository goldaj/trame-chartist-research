# J+1 · Rang d'innovation de paramètre : le taux simple et le retard dominent

[Protocole](PROTOCOL.md) fixé au commit `b3132be3197043bf10bf2a3b4f9408870c054b77`. 512 mots, 4 608 préfixes, 134 discordances finales MAG/SURP, identité rationnelle et inversion exactes, deux replays identiques. 48 évaluations sur six fenêtres historiques, aucune réserve. Les 32 transitions passées et sept quantités précédentes sont disponibles avant la cible ; la dernière transition est déjà connue.

| Fenêtre | LAST | COUNT8 | SURP | RATE | MAG | JOINT | LAG | ROT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015–2015 | 44.059 | 56.571 | 49.291 | 44.059 | 44.059 | 47.267 | 44.059 | 48.044 |
| 2016–2016 | 46.932 | 55.256 | 47.793 | 49.606 | 48.278 | 51.090 | 48.883 | 53.288 |
| 2017–2017 | 46.597 | 49.180 | 53.989 | 48.929 | 48.446 | 54.434 | 49.488 | 52.821 |
| 2018–2018 | 44.368 | 50.620 | 45.544 | 56.169 | 45.345 | 51.662 | 55.632 | 46.756 |
| 2019–2019 | 51.005 | 50.506 | 52.153 | 49.376 | 51.675 | 51.938 | 52.651 | 53.399 |
| 2020–2021 | 57.362 | 53.069 | 52.229 | 50.927 | 52.896 | 52.268 | 54.313 | 51.169 |

| Fenêtre | MAG vs LAST borne 5% (pp) | MAG vs SURP | MAG vs RATE | MAG vs ROT | MAG vs LAG | MAG / SURP codes différents | MAG / RATE différents |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 0.000 | -8.985 | 0.000 | -7.442 | 0.000 | 41 | 142 |
| 2016 | -3.427 | -2.218 | -6.403 | -10.098 | -8.903 | 55 | 134 |
| 2017 | -1.794 | -8.744 | -3.993 | -7.878 | -5.312 | 69 | 105 |
| 2018 | -2.358 | -4.614 | -18.409 | -6.544 | -16.300 | 57 | 124 |
| 2019 | -3.698 | -4.182 | -2.760 | -6.248 | -4.939 | 56 | 134 |
| 2020 | -8.022 | -1.485 | -1.529 | -0.558 | -5.489 | 82 | 294 |

Le rang du produit est distinct des deux composants, sans preuve de gain. En 2018, RATE56,169 contre LAST44,368 (borne +6,032 pp) et COUNT8 50,620 (+0,831 pp) ; le retard MAG LAG55,632 bat lui aussi COUNT8 (borne +0,221), tandis que MAG45,345 échoue. En 2017, JOINT54,434 contre LAST46,597 (+2,801), mais sous ses témoins appariés en borne. Aucune transportabilité : sur 731 jours 2020/21, MAG52,896 % fait 127 réparations et 136 nuisances par rapport à LAST57,362, borne−8,022 pp. SURP52,229, RATE50,927, LAG54,313 ; MAG ne domine pas tous les témoins. 82 discordances MAG/SURP, 294 MAG/RATE, 148 MAG/ROT et 311 MAG/LAG : les codes changent mais pas en faveur d'une prévision confirmée.

Aucun seuil retouché, aucune promotion. TWIN gelé 56,317 % descriptif seulement ; pas de vecteur de comparaison sur ces origines. [Code](replay.cjs) · [Agrégats](metrics.json).
