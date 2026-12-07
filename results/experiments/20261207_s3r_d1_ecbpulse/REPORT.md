# D1-343 · ECBPULSE : aucune amélioration avec le seul calendrier BCE

Le [registre](../20261207_s3r_d1_ecbregister/register.json) fixe 40 dates régulières, avec disponibilité simulée deux jours plus tard. Sur l’historique de chaque mois, le décodeur compare l’erreur de TWIN les jours d’impulsion à son erreur les mêmes jours de semaine sans impulsion. Les deux témoins décalent les 40 dates d’une ou deux semaines : aucun chevauchement avec les dates réelles, un cas du second témoin hors cohorte, et 39 samedis + un vendredi avant ce retrait. L’urgence n’est pas incluse. Aucune hypothèse de surprise ou d’heure de première publication.

| Bras (1 826 jours) | Précision directionnelle équilibrée | Brier ↓ | Jours corrigés |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | 0 |
| BCE à J+2 | 54,487 % | 0,247785 | 31 |
| Témoin à J+9 | 54,521 % | 0,247869 | 32 |
| Témoin à J+16 | 54,622 % | 0,247748 | 31 |

Le vrai calendrier change 10 directions, fait **−0,034 point** face à TWIN (IC mensuel apparié [−0,359 ; +0,291] point) et ne bat pas les témoins. Le témoin à deux semaines dépasse nominalement TWIN, pas une preuve d’effet. Trop peu d’impulsions et de changements pour conclure sur d’autres états macro ; cet essai ne mesure pas la réaction immédiate ni la teneur des décisions.

Fixtures : délai, jours de semaine, repli, invariance aux labels futurs. Deux exécutions identiques octet pour octet, [code](../../../research/s3r_d1/ecbpulse_d1_343.py), [protocole](PROTOCOL.md), [agrégats](metrics.json). Réserve fermée.