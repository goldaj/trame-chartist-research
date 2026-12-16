# J+1 — Retour des clôtures sur le vote des heures à volume en hausse

BTC/USD Bitstamp, 366 cibles 2020 et 365 cibles 2021 dans chaque bras. Même cible à la prochaine clôture UTC, sans filtrage. Environ 11,8 heures sélectionnées par jour. Le masque tourné modifie le vote dans 188 et 166 cas. L’amorce contient 1 075 jours ; fenêtre glissante de 180 jours, seuil de TWIN inchangé.

| BA directionnelle | 2020 | 2021 |
|---|---:|---:|
| TWIN | **56,652 %** | **55,698 %** |
| Vote simple des corps horaires | 54,533 % | 55,630 % |
| Volume et apprentissage à la clôture | 56,369 % | 54,466 % |
| Volume, mêmes règles avec clôtures retardées de sept jours | 55,270 % | 54,185 % |
| Masque volume tourné, apprentissage immédiat | 50,688 % | 53,450 % |

La réponse immédiatement disponible fait **+1,099 puis +0,281 point** contre le retard de sept jours. Les deux intervalles mensuels appariés recouvrent zéro : [-1,263 ; +3,441] et [-2,494 ; +3,291]. Le score reste sous TWIN les deux années. Brier du bras immédiat : 0,240256 puis 0,250632 ; TWIN : 0,243257 puis 0,249911. Ce test ne tranche pas l’intérêt de la boucle « prévision, note, puis apprentissage » pour les autres grammaires ; il tranche la promotion de ce candidat, non retenu. La rotation ne démontre pas à elle seule une contribution robuste par rapport au score de référence.

Précontrôle UTC (origine normale et jours de changement d’heure), trou refusé, mutation du label futur et fixture masques vérifiés. Exécution : `python check.py parent.py loader.py` dans le dossier du jeu de données, après le précontrôle UTC, en un fil BLAS. [Parent](../20261215_d1_minute_ordinal_displacement_conflict/check.py) blob `df9c2a3a0cd61f89b92cf905e40bbf066bf4a72b`, chargeur `10c6180e85ec6d893f128f902da9568d4825835b`, empreinte H1 `ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546`. Aucun prix ou résultat par cas publié. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée.
