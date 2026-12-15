# D1 · Le calendrier CFNAI ne suffit pas à localiser les corrections

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json) · [36 éditions d’origine](../20261215_world_cfnai_2020_vintage_chain/REPORT.md). Les vraies dates désignent les dates/embargos attestés, et non le délai de réception. Toutes les valeurs de série sont exclues de ce test. TWIN global **54,521 %** sur **1 826 jours**, repli sur toute origine non activée, y compris 2017–18 non qualifiées.

| Fenêtre après embargo | Origines activées / erreurs | Plafond réel des corrections | Plafond d’un témoin +7 jours |
|---|---:|---:|---:|
| 1 jour | 36 / 11 | 55,148 % | 55,283 % |
| 3 jours | 108 / 46 | 57,105 % | 57,343 % |
| 7 jours | 252 / 118 | 60,928 % | 60,886 % |

À 1 ou 3 jours, corriger toutes les erreurs éligibles ne suffirait pas pour 60 %. À 7 jours, il faudrait récupérer **85,52 % du poids réparable sans nouvelle erreur**. La moitié ne donnerait que **57,724 %** ; le placebo de même jour de semaine est quasiment au même plafond. Les 252 jours forment **36 blocs** au maximum, pas 252 publications indépendantes. Cette expérience ne juge pas les valeurs ni les révisions CFNAI persistantes au-delà du créneau.

Garde UTC exécuté, empreintes des trois agrégats d’origine et de TWIN vérifiées. `python check.py TWIN_NPZ METRICS_2019 METRICS_2020 METRICS_2021`. Aucun prix, cas publié ni accès à la réserve.
