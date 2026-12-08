# D1-388 RUNMETER — la parité des séries de signes ne prédit pas mieux
[Protocole gelé](PROTOCOL.md) · [Agrégats](metrics.json) · [Code](../../../research/token_grammar/runmeter_d1.py)

Sur 1 826 jours, dont 1 706 ajustables, 68,43 % des 13 895 mots clos avaient une longueur impaire (fenêtres qui se chevauchent). La série encore ouverte avait en moyenne 1,81 bougie.

| Correction de TWIN | Exactitude équilibrée | Brier | Décisions différentes de TWIN |
|---|---:|---:|---:|
| Parité | 52,486 % | 0,247895 | 356 |
| Durée brute relative | 52,902 % | 0,247765 | 186 |
| Parité de la veille | 52,647 % | 0,247949 | 261 |
| Résumés sans grammaire | 52,707 % | 0,247774 | 188 |
| TWIN | 54,521 % | 0,247736 | 0 |

Écart parité–TWIN −2,034 points, IC 95 % par rééchantillonnage des mois [−3,867 ; −0,251] points. L'intervalle de l'écart parité–durée traverse zéro. Rien ne justifie de préférer la parité ni de chercher un autre modulo sur ce même test. Réserve 2022–26 fermée.

Reproductibilité : Python 3.12.16, CPU à un fil, `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/runmeter_d1.py daily388/a`. Fixtures et hachage de la source vérifiés. Deux répétitions identiques octet pour octet ; SHA-256 agrégat `775000e922da98fe4add60aec784453f9dbd652ef17c6f22b3cf17cd0d862a2b`, archive privée `6a92d96e0485a3ac8380414e7b49343f5326ac83aee6e617a031a70fcfa2e313`. Aucune prévision individuelle publiée.
