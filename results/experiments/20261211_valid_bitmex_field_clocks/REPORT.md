# BitMEX : un ticker récent ne rafraîchit pas tous ses champs

Dans les [six tranches natives](../20261211_world_bitmex_native_updates/REPORT.md), sur 912 mises à jour `instrument` : 68 contiennent `markPrice`, 59 `indicativeSettlePrice`, 58 `openInterest`, jamais les trois dans le même message. Le champ natif `indicativeSettlePrice` n'est pas assimilé ici à l'index normalisé. Cette première mesure porte sur présence de clés, pas variation économique.

Dans les [six journées normalisées](../20261211_h1_bitmex_2020_ticker_panel/REPORT.md), parmi **573 847 paires adjacentes**, aucun triplet marquage/index/intérêt ouvert ne change d'un seul coup. Les trois valeurs se répètent dans **388 785 paires (67,75 %)** ; une seule change dans 108 717 paires. C'est un constat de valeurs, pas une mesure de la fréquence exacte des rafraîchissements : un champ peut être réémis à valeur identique. Pour un pilote horaire, tester l'âge par champ ou un garde-fou causal ancré sur la dernière variation observable, conserver les valeurs inconnues et comparer à une règle qui ne lit que les âges. Ne pas traiter chaque ligne comme un nouveau paquet d'informations synchrones.

Rejouer `python audit.py cache-brut/*.ndjson cache-ticker/*.csv.gz`. Aucun prix ou résultat par origine publié ; pas de score.
