# Reconnexion des intervalles H+1 · qualification arrêtée avant fit

[Protocole avant résultats](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 16 archives natives BTC/USD horaires SHA256 conformes, 7 776 mots /38 880 préfixes; 144/6002/7128 différences synthétiques RECONNECT vs MERGE/OVERLAP/FIX4, parité avec la qualification JS, réflexion/translation exactes. Deux replays identiques SHA256 de la sortie JSON triée `70836d9751d3a90feb95a76f7a6ebe37f7787099491e50aec1d95008ce426740`.

| Segment | RECONNECT clôtures | Avant cap 8 | MERGE avant cap | OVERLAP clôtures | Code RECONNECT ≠ FIX8 |
|---|---:|---:|---:|---:|---:|
| 2018-01-01 | 1095 | 1 | 1 | 2189 | 5642/8740 |
| 2019-08-01 | 182 | 0 | 0 | 365 | 0/1444 |
| 2019-11-01 | 182 | 0 | 0 | 365 | 0/1444 |

**Critère de qualification préenregistré non atteint.** L'unique fermeture précoce en 2018 (1/1 095 = 0,0913 %) déphase l'horloge et change 5 642/8 740 codes, mais ne constitue pas 5 642 événements distincts. En 2019, les deux fenêtres sont exactement FIX8 ; aucun événement de reconnexion anticipé. Cette observation est précisément le cas de phase persistante que le rapport historique FORMSTOP-RESTART signalait : une rare modification du découpage peut changer un grand nombre de codes en aval. L'OVERLAP se ferme toujours à 4. En cohérence avec la qualification préalable, le code s'arrête avant calcul des labels et fit. Aucun score H+1 ajouté, aucune preuve de pouvoir prédictif, aucune adaptation de seuil. Les contrôles sont utiles pour écarter un découpage sans dépenser un nouveau budget de fit. 

Rejouer `python run.py <archives 2018 S1> <2018 T3> <2018 T4> <2019 quatre mois>` avec les SHA indiqués. Pas de prix ni de prévisions par cas, réserve fermée.
