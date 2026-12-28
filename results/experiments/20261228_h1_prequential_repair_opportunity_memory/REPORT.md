# Mémoire préquentielle des occasions de réparation H+1

**Le résultat J+1 ne se transpose pas.** CUMUL reste fermé aux deux fenêtres : ses directions sont identiques à LAST fixe et online. Sur août–septembre 2019, tous les modes à mémoire limitée dégradent le repère. Sur novembre–décembre, ALL16 apporte trois directions nettes, mais borne descriptive −0,816 point et effet opposé dans la première fenêtre. Aucun 60 % causal.

[Protocole](PROTOCOL.md) épinglé à `7e5c783212f8a9b0e30fc8fb67b5d2ef964d5cd8`, [code](run.py), [agrégats](metrics.json), 16 sources natives SHA vérifiés, 3 124 fixtures de partition + 3 de chronologie, 11 499 paires légales après prédiction, 90 cibles de chauffe ; deux sorties JSON Python triées identiques à l'octet (SHA-256 `9293895f13f94f6ea33b58436ba4b92d3b7f701f5431f0cd37a7ff4009cf6dc5` avant remise en forme). 8 727 cibles TRAIN 2018, 1 431 cibles par fenêtre DEV sans reconstruire octobre. Etat d'apprentissage conserve les seules cibles résolues. Le second début dispose de 10 158 cibles (dont première fenêtre), référence fixe non refittée.

| Lecture | Août–septembre | Novembre–décembre |
|---|---:|---:|
| LAST-FIX | 55,087 % | 56,891 % |
| LAST-ONLINE | 55,087 % | 56,891 % |
| CANDIDATE | 51,626 % | 52,740 % |
| CUMUL | 55,087 % | 56,891 % |
| RECENT16 | 53,188 % | 55,872 % |
| LAG16 | 53,815 % | 55,451 % |
| ALL16 | 53,132 % | 57,089 % |
| RECENT16-PREVSTATE | 53,468 % | 55,244 % |
| ORACLE-CANDIDATE | 64,455 % | 67,434 % |

### Le problème de discrimination

Candidat exclusif : 317 (134 R/183 H) puis 361 (151 R/210 H) bascules. CUMUL refuse toutes les bascules. RECENT16 en première fenêtre accepte 78 occasions (25 R/53 H), puis 93 (39 R/54 H). Le témoin LAG16 donne 53,815/55,451 %. ALL16 donne 53,132/57,089 % : première fenêtre −28 net (30 R/58 H), seconde +3 (47 R/44 H), borne −0,816 vs LAST, +0,312 vs LAG16 seulement. Le retard de deux occasions perd aux deux fenêtres. L'oracle 64,455/67,434 % est non causal, et ne constitue aucune démonstration prédictive. Les 16 dernières occasions ne constituent pas une estimation robuste de l'utilité d'une correction.

Les dates appariées diffèrent de CUT gelé 55,308 % (descriptif). Pas de réserve, ordre, prix brut ou prédiction individuelle publiée. **16 évaluations causales, 2 oracles, aucun gain transporté.** Ne pas optimiser la longueur de mémoire sur ces fenêtres.
