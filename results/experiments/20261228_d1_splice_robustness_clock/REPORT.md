# Robustesse à la perte de variations contiguës · J+1

[Protocole avant calcul](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json).

**Pas de gain transportable.** La contrainte BOTH est distincte du retrait individuel et du retrait adjacent, mais ne permet pas de franchir le plafond. 54 ajustements, 6 fenêtres chronologiques, 9 bras, BTC/USD Bitstamp D1 2012–2021, pas de réserve. Témoins locaux appariés, TWIN gelé descriptif uniquement.

| Fenêtre | LAST BA | BOTH | ONE | ADJ | ANY2 | CLOCK-LAG | Δ BOTH borne vs LAST (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 % | 52,203 % | 51,636 % | 49,809 % | 53,397 % | 52,748 % | 2,964 |
| 2016 | 53,068 % | 45,852 % | 50,870 % | 51,044 % | 45,733 % | 48,498 % | -12,657 |
| 2017 | 46,597 % | 45,585 % | 48,488 % | 52,620 % | 50,855 % | 48,428 % | -6,271 |
| 2018 | 44,368 % | 49,887 % | 50,894 % | 48,596 % | 47,205 % | 51,590 % | 1,880 |
| 2019 | 51,005 % | 52,517 % | 51,271 % | 55,675 % | 52,832 % | 46,185 % | -6,019 |
| 2020–21 | 57,362 % | 51,136 % | 51,359 % | 47,639 % | 49,030 % | 53,023 % | -10,406 |

Sur 731 jours 2020/21, BOTH = 51,136 % vs LAST 57,362 %, 350 décisions modifiées (151 réparations,199 dégradations), borne −10,406 pp. BOTH est légèrement supérieur à ADJ, borne +0,410 pp, mais inférieur à ONE en point et CLOCK-LAG en point, bornes négatives (−4,421/−5,318 pp). Le code de token diffère 538 fois de ONE, 176 de ADJ, 493 de ANY2, 690 de FIX4, 399 de CLOCK-LAG, 104 de TOKEN-LAG. Ce n'est pas une grammaire vide ; la séparation ne devient pas un gain prédictif.

En 2019, BOTH 52,517 %, seulement +5 réponses nettes vs LAST, borne −6,019 pp ; borne +2,346 vs CLOCK-LAG, négative vs ONE/ADJ et LAST. Les améliorations locales 2015 et 2018 sont à interpréter avec la faiblesse du témoin LAST (44,059 % et 44,368 %) : son inversion descriptive dépasse plusieurs variantes. Aucun résultat à promouvoir.

**Contrôle mathématique** : si N≠0, écrire z_i=sign(N)w_i. ONE équivaut à |N|>max(z); ADJ à |N|>max(z_i+z_{i+1}); ANY2 à |N|>somme des deux plus grands z. Pour un mot de moins de trois éléments, le protocole impose faux. Sur 15 625 mots synthétiques, 93 750 préfixes comparés au retrait explicite, 10 682 préfixes ONE seul et 2 262 ADJ seul. BOTH/ONE frontières différentes sur 5 568 mots ; BOTH/ADJ 288, BOTH/ANY2 3 070. Invariance de signe des frontières, préfixes, 536 événements CLOCK-LAG sur le marché ; aucun raccord de données après 2021. Deux calculs exactement identiques (15,464 et 14,782 secondes, exécution JS mono-isolat). Ne pas retuner les seuils sur ces données.
