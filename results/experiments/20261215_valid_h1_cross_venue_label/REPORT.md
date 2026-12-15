# VALID — le choix de la place change plus de labels horaires que journaliers

**681/17 466 heures (3,90 %)** ont des signes différents entre Bitstamp BTC/USD et Binance BTC/USDT au même départ et à la même arrivée UTC. Les 17 466 cours reconstruits Bitstamp reproduisent exactement la classe de référence. Désaccords : 483 en 2020, 198 en 2021, contre [5/729 au quotidien](../20261215_valid_d1_cross_venue_label/REPORT.md) sur la période comparable.

| Amplitude Bitstamp | Origines | Désaccords |
|---|---:|---:|
| ≤1 pb | 322 | 157 |
| (1,5] pb | 1 214 | 329 |
| (5,10] pb | 1 572 | 146 |
| >10 pb | 14 358 | 49 |

632 des 681 divergences sont donc ≤10 pb, mais la queue mérite un contrôle distinct : le maximum des amplitudes Bitstamp avec désaccord est **490,99 pb** en 2020. Ni erreur ni cause particulière n’est démontrée par ce maximum ; il combine potentiellement événements de marché, source et numéraire. L’identité de la variation du ratio et sa garde suffisante ont été vérifiées (16 136 origines certifiées). Aucun cas individuel publié.

Avec exactement les mêmes prévisions CUT, la précision équilibrée passe de **55,30 % à 55,19 %** sous la cible alternative. En choisissant a posteriori n’importe quel sous-ensemble des désaccords, la plage exacte est **53,30–57,20 %** sur le lot combiné, et même la borne 2020 seule reste à 59,53 %. Ces bornes considèrent uniquement le choix entre les deux séries, pas toutes les erreurs possibles. Leur calcul repose sur la monotonie de la précision équilibrée lorsqu’on rend une prévision correcte en modifiant seulement son label ; contrôlé contre 128 petits cas exhaustifs. Ne pas supprimer les petites variations ni changer la cible.

[Protocole](PROTOCOL.md), [chiffres](metrics.json), [lecteurs H1](../20261215_h1_cross_venue_close_shape/check.py), `python check.py <cache> <sorties CUT> <check.py lecteurs>`. Aucun fit ni réserve.
