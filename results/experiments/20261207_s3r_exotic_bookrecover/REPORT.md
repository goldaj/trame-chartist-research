# H1-292 BOOKRECOVER : cinq minutes sans réinitialisation après le croisement

Le [protocole](../../../research/s3r_exotic/PROTOCOL_292_BOOKRECOVER.md) a été gelé en `936634f52ace0935145b69c9c552e761830e0650`. La requête unique à l'API replay documentée du premier juillet 2021 a reçu 557 messages sur cinq minutes, dont un snapshot initial. La première minute reproduit les compteurs H1-289 : 77 états valides, un carnet croisé et 33 deltas sans état.

| Minute | Messages | État strict à la fin | Avec dernier état périmé | Minute isolée valide |
|---:|---:|---|---|---|
| 1 | 112 | Non | Oui | Non |
| 2 | 109 | Non | Oui | Non |
| 3 | 110 | Non | Oui | Non |
| 4 | 113 | Non | Oui | Non |
| 5 | 113 | Non | Oui | Non |

Le replay ne redémarre jamais dans cette fenêtre. Il dénombre 478 deltas sans état au total, dont un avant le snapshot initial. Le témoin périmé donnerait cinq faux états disponibles : nul motif de les compter comme valides. Une seule fenêtre ciblée sur un incident : ni fréquence générale ni causalité du défaut mesurée. Ne pas entraîner sur ce matériau ; il faut une source avec réinitialisations auditables et couverture plus large ou passer à un autre capteur.

Exécuter `python -m research.s3r_exotic.bookrecover_h1_292 --out exotic292` avec le cache épinglé (138 393 octets compressés ; SHA-256 `b90b1e6224f3796aac848f2379348b80fb8a67ac679d67f0ba7b7a6a0f5972d4`). Le drapeau `--fetch` correspond à la seule requête réseau. Fixtures de croisement, trou et redémarrage réussies ; second calcul local identique. Aucun carnet brut publié, aucun fit, aucun score directionnel, réserves préservées.
