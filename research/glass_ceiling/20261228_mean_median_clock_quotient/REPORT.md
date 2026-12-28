# Quotient exact de l'horloge moyenne/médiane

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/7b75854a5a73ddc585dfc2ab675afa7ee0c6c529/research/glass_ceiling/20261228_mean_median_clock_quotient/PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json)

## Identité

Soit p hausses, q baisses, z zéros, n=p+q+z. V=sgn(p−q). M est le signe de la médiane des déplacements. Si p>n/2, M=+1 ; si q>n/2, M=−1. Si n est impair et aucune majorité absolue, M=0. Si n est pair, p=n/2 et z>0 implique M=+1 (les centraux sont 0 et une hausse) ; symétriquement q=n/2 et z>0 implique M=−1. Si p=q=n/2, z=0, M=sgn(min hausse − min amplitude des baisses). Sinon M=0.

Donc M et V **ne sont jamais strictement opposés**. Une clôture MED sans UNIT n'est possible que pour une longueur paire, sans zéro, avec autant de hausses que de baisses et une médiane non nulle ; une clôture UNIT sans MED suppose au moins un zéro et une médiane nulle. Dans chaque cas, le total doit évidemment s'opposer au signe non nul et la longueur être admissible. Ces conclusions portent sur le même préfixe, pas sur les segments devenus différents après une première clôture.

Témoins : `[-4,-1,+2,+2]` MED seul au quatrième pas (net −1, médiane +0,5, vote 0) ; `[-4,0,0,0,+1,+1]` UNIT seul au sixième (net −2, médiane 0, vote +1). Ce ne sont ni des observations de marché ni des fréquences prévues.

## Énumération exhaustive

625 536 mots non vides : 488 280 sur cinq niveaux jusqu'à huit lettres, 137 256 sur sept niveaux jusqu'à six. Tous les signes médians du quotient correspondent au tri indépendant ; aucune opposition M/V et aucune fermeture exclusive hors de ses conditions nécessaires.

| Alphabet, longueur max. | Mots longueur max. | Première frontière égale ou absente | MED plus tôt | UNIT plus tôt |
|---|---:|---:|---:|---:|
| 5,8 | 390 625 | 389 125 | 0 | 1 500 |
| 7,6 | 117 649 | 114 981 | 1 732 | 936 |

Pour le deuxième lot, non-clôture avant six est codée comme absence, et non comme fermeture au cap8. Sur cinq niveaux, la première clôture MED avant le cap n'existe qu'aux longueurs 5/6/7 ; 15 états d'émission (longueur, net, médiane, événement) distincts. Sur sept niveaux, clôtures aux longueurs3/4 sont possibles. Dans le marché réel, l'enveloppe MED pré-cap contient seulement les deux paires opposées pour chacune des longueurs3–7 (10 symboles), plus au plus neuf paires au cap8 ; ce n'est pas une preuve de réalisation de toutes les paires pour tout alphabet. UNIT permet en plus une médiane nulle lorsque le vote strict déclenche. 

Cette identité explique pourquoi une fixture courte à faibles amplitudes ne distinguait pas les frontières et indique quelles observations peuvent réellement changer le mécanisme. Elle **ne démontre aucun gain de direction** : les deux pilotes ont échoué à transporter l'effet. Aucun nouveau backtest, ni données, ni réserve. Rejouer `node run.js`.
