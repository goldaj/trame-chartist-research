# H+1 : l'inversion du dernier signe est stable sur ce TRAIN, contrairement à J+1

[Protocole avant fit](PROTOCOL.md) · [Code](runner.py) · [Agrégats](metrics.json). 16 archives Bitstamp natives BTC/USD, hashes vérifiés ; 8744 TRAIN 2018, 2896 heures TEST août–septembre puis novembre–décembre 2019, support exactement le lot pile H1. Trois blocs sans traverser les trous. Deux replays identiques, SHA256 `b5dcd61ea8adf34f576ec8951df7c6a0f55c7d161b3ba10a3af3b1d8bbbac225`. Fixtures nulle et déterministe. Trimestres TRAIN de date de clôture à intervalles fermés à droite (dernière clôture exactement minuit appartient à la bougie antérieure).

**Sur le TRAIN, différence P(hausse suivante | hausse récente) − P(hausse suivante | non-hausse récente) = −12,446 points de pourcentage.** Bootstrap blocs 24h : [−14,394 ; −10,492] pp ; blocs 168h : [−14,557 ; −10,616] pp. Les deux intervalles sont entièrement négatifs ; les sept amorces concordent et les quatre trimestres UTC donnent la même orientation. Contraste avec le [test J+1](../20261227_grammar_d1_orientation_stability_gate/REPORT.md), six intervalles TRAIN traversant zéro. Ces mesures décrivent une association passée de la cible, pas sa cause, son exploitabilité financière, ni un horizon futurement indépendant.

| Bras | Total BA | Août–sept. | Nov.–déc. | Changements vs LAST | Borne delta (pp) |
|---|---:|---:|---:|---:|---:|
| LAST | 55,896 | 54,895 | 56,911 | 0 | 0,000 |
| PERSIST | 44,104 | 45,105 | 43,089 | 2896 | -14,710 |
| REVERSE | 55,896 | 54,895 | 56,911 | 0 | 0,000 |
| CONSTANT | 50,000 | 50,000 | 50,000 | 1479 | -7,355 |
| PREFIX | 55,896 | 54,895 | 56,911 | 0 | 0,000 |
| ERA | 55,896 | 54,895 | 56,911 | 0 | 0,000 |
| BLOCK-GATE24 | 55,896 | 54,895 | 56,911 | 0 | 0,000 |
| BLOCK-GATE168 | 55,896 | 54,895 | 56,911 | 0 | 0,000 |

BA en %. LAST, REVERSE, PREFIX, ERA et les deux BLOCK-GATE reproduisent **exactement les mêmes 2896 décisions** (55,896 %, 54,895 % et 56,911 % sur les tranches distinctes). PERSIST 44,104 %, CONSTANT50 %. Pas d'apport incrémental de la méthode d'incertitude. Mais elle discrimine cette relation stable sur les données qualifiées de la quasi-indifférence à J+1. Ce résultat suggère de concentrer les nouveaux tests H+1 sur les erreurs qui restent **après** ce témoin simple, et de qualifier la stabilité de la relation avec d'autres lieux de cotation / conventions de close déjà autorisés, plutôt que multiplier les variantes de son orientation. Aucun jugement causal sur le rebond de cotation n'est établi. CUT historique non apparié, aucune nouvelle référence promue, aucun 60% confirmé, réserve 2022–26 intacte.

Huit bras principaux (plus sous-fits qualification), diagnostics par tranche non comptés à nouveau. Aucune donnée brute ni prévision par origine publiée.
