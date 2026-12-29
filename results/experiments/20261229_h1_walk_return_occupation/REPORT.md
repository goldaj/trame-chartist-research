# H+1 — Grammaire des retours aux niveaux de référence

**Conclusion : pas de gain robuste.** Deux replays identiques (SHA-256 5b4c8884db940ce75888fa5dd4f81d9462b7cf8ac467b610e6d4988ab6531335). 20 évaluations, 16 SHA, 4 323 TRAIN, 4 416 inutilisées, 1 443 + 1 443 DEV, 376 contrôles de préfixe. 256 mots synthétiques, 70 fermés, 28 signatures distinctes, 152 balances changent sous réversion.

| Bras | Août–sept. BA % | Borne vs LAST pp | Nov.–déc. BA % | Borne vs LAST pp |
|---|---:|---:|---:|---:|
| LAST | 55.099 | 0.000 | 56.902 | 0.000 |
| COUNT8 | 55.381 | 0.000 | 56.764 | -0.349 |
| ORIGIN-VISITS | 55.099 | 0.000 | 56.902 | 0.000 |
| END-VISITS | 55.099 | 0.000 | 56.902 | 0.000 |
| ORIGIN-LEAVE | 55.099 | 0.000 | 56.902 | 0.000 |
| END-LEAVE | 55.099 | 0.000 | 56.902 | 0.000 |
| VISIT-BALANCE | 55.099 | 0.000 | 56.902 | 0.000 |
| BALANCE-REV | 55.099 | 0.000 | 56.902 | 0.000 |
| RETURN-COUNT | 55.786 | -0.110 | 56.782 | -0.850 |
| RETURN-ROUTER | 55.381 | 0.000 | 56.764 | -0.349 |

Origine et fin diffèrent dans 862/814 codes de visites et 868/817 codes d'âge. Malgré cette diversité, six bras visites/âge/balance/réversion reproduisent LAST sur toutes les origines. La balance réversée est un relabel par construction. RETURN-COUNT modifie 74/44 décisions et atteint 55,786 % contre 55,099 % sur la première fenêtre (41 réparations/33 préjudices ; borne −0,110 pp contre LAST, −0,364 contre COUNT8), mais 56,782 % contre 56,902 % ensuite (21R23D). RETURN-ROUTER actif 430/403 fois mais exactement COUNT8. Ni effet robuste ni transport, aucune modification du protocole. Réserve fermée ; pas de conclusion BTC production ou rentabilité.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Mesures](metrics.json)
