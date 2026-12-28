# Horloge de séparation des intervalles d'optima · BTC J+1

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/commit/79f9b716b3e08af33781be7e4bf463b5cfd75441) · [Code](run.js) · [Agrégats](metrics.json)

**Pas de gain directionnel confirmé.** Distinguer une vraie séparation des ensembles d'optima du simple changement du premier optimum produit une segmentation différente, mais l'horloge DISJOINT ne dépasse pas le témoin LAST avec borne comparative positive sur aucune des six fenêtres.

## Vérification synthétique

Sur 16 384 mots de sept rangs, 98 304 préfixes comparés par énumération et par intersection des contraintes de séparation au rayon admissible ; les bornes des optima et le rayon minimal concordent. 5 090 mots ont une première fermeture DISJOINT différente de LEFT (présence ou instant). 6 160 déclenchent DISJOINT avant la fin (le plafond de huit n'est jamais atteint dans ces fixtures). Le test porte sur un alphabet fini, pas sur une distribution de marché. Invariance causale des préfixes, décalage d'horloge exact. Les deux sorties sont identiques, durées mesurées 9,231 et 8,348 s.

## Résultats appariés

| DEV | LAST | DISJOINT | LEFT | UNIQUE | CLOCK-LAG | FIX4 | TOKEN-LAG | Borne Δ DISJOINT vs LAST (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 | 47,483 | 48,643 | 48,278 | 47,163 | 50,005 | 42,960 | -1,448 |
| 2016 | 46,932 | 47,408 | 50,971 | 50,229 | 49,332 | 51,273 | 51,905 | -4,722 |
| 2017 | 46,597 | 47,918 | 46,768 | 47,213 | 51,236 | 49,377 | 45,796 | -3,297 |
| 2018 | 44,368 | 46,782 | 51,147 | 45,513 | 50,608 | 51,284 | 50,900 | -2,029 |
| 2019 | 51,005 | 47,328 | 52,315 | 49,892 | 49,064 | 46,500 | 45,788 | -7,995 |
| 2020–21 | 57,362 | 52,729 | 51,304 | 52,217 | 50,283 | 54,770 | 53,750 | -8,769 |

Sur 731 jours 2020–21, DISJOINT 52,729 % vs LAST 57,362 %, 94 réparations et 134 dégradations ; borne −8,769 pp. DISJOINT dépasse LEFT 51,304 % et CLOCK-LAG 50,283 % en score ponctuel, mais les bornes −2,089 et −1,187 pp ne soutiennent pas un effet. FIX4 54,770 % domine la règle dynamique. Les codes DISJOINT diffèrent de LEFT sur 319/731 origines, de UNIQUE sur 315, de CLOCK-LAG sur 326, de FIX4 sur 586 et de TOKEN-LAG sur 94. Sur tout l'historique qualifié, 532 fermetures DISJOINT, 609 LEFT, 501 UNIQUE, 532 CLOCK-LAG et 909 FIX4 ; les effectifs ne sont pas un score et ne permettent pas de confondre les origines. AGE échoue à 46,487 % sur la même fenêtre. Les scores LAST inférieurs au hasard de 2015–18 expliquent pourquoi certains témoins les battent localement : aucun résultat n'autorise une réorientation a posteriori.

48 ajustements (8 bras × 6 fenêtres) ; CSV Bitstamp épinglé, lignes pré-2022 seulement, FNV conforme. Code JS et agrégats reproductibles, un seul thread, pas de prix brut par date, aucune réserve ouverte. Ne pas retoucher les seuils sur ce lot. Le résultat étend le diagnostic de l'alias des départages : la distinction de frontière est réelle sans valeur prédictive démontrée.
