# GRAM · À clôture fixe, les vétos laissent une trace distincte

Protocole préalable 9e3570e8f57fc322916d89fd9a265d57765e6c03. 355 fenêtres TRAIN 2020, sans aucune cible BTC, chaque parseur émet exactement un token au dernier close, mêmes 24 heures et même marge. Échange des noms d’actifs et invariance au suffixe contrôlés.

| Mesure de représentation (sur 355 fenêtres) | État + | État − |
|---|---:|---:|
| État local différent de l'état plat | 48 | 50 |
| De ces différences, sans choc terminal du même signe | 18 | 20 |
| De ces différences, état local inchangé en renversant les 23 premiers rangs | 43 | 39 |
| État local différent après renversement | 17 | 30 |
| État plat différent après renversement | 9 | 9 |

Le mécanisme n’est pas invisible à horloge identique : il garde le dernier armement séparément par actif. Mais la majorité des différences d’état local/plat **subsiste au renversement** ; le signal est souvent une distinction de contenu terminal ou de compétition entre actifs, pas une preuve d'ordre. Seules 5 des 48 divergences positives et 11 des 50 négatives ont un état local qui change au renversement. Il faudrait battre le témoin même durée et même dernier close avant d'attribuer une performance à la structure temporelle. Aucun ajustement, MONITOR ou score.
