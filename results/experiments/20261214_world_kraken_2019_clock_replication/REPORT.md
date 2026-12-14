# WORLD — la précision d'horloge Kraken se réplique sur une autre date

Fenêtre gelée 17 janvier 2019, 12h00–13h00 UTC. Deux interfaces HTTP 200 : **187/187** transactions, la page Trades dépasse la fin d'heure. Par couple prix/quantité, **146 rapprochements non ambigus** (78,1 % des 187 lignes), 6 clés communes ambiguës. Les 146 écarts d'horloge vont de −179 à +194 ns (médiane +17 ns), tous sous le seuil ±500 ns établi avant lecture. Cas indépendant de la fenêtre 2016, pas une validation de couverture annuelle. Aucun appariement affirmé pour les autres lignes.

Les 187 timestamps PostTrade de publication sont identiques aux timestamps de transaction correspondants. Additionnées aux 88 de 2016, **275 égalités** : aucune mesure séparée de la réception n'est établie. Une source de marché peut être utilisée sous hypothèse prudente d'embargo, mais ne doit pas servir à prétendre une antériorité au niveau microseconde. La suite utile est une source historique dense ou une quantification du budget de collecte, pas une troisième preuve ponctuelle du même type.

Reproduction : `python world_kraken_2019_clock_replication.py` (deux GET, module auxiliaire inclus). Aucun ajustement, examen de compte, prix individuels ni lecture de réserve.
