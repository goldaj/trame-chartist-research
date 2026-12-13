# WICKVETO : le tassement de la coupe est presque entièrement attendu

Sur les **1 706 mêmes origines ajustables** que le rapport historique, compter quand survient la troisième contradiction corps/mèche. Le contrôle réarrange uniformément leur position dans la fenêtre déjà close, en conservant exactement le nombre de contradictions de chaque journée.

| Fenêtre de 24 h | Coupe réelle au premier instant autorisé (h6) | Attendue après mélange | Entropie réelle / témoin |
|---|---:|---:|---:|
| Originale, fin 00:00 UTC | 1 266 / 1 706 (74,21 %) | 1 269,51 (74,41 %) | 1,425 / 1,423 bits |
| Même règle, fin 23:00 UTC | 1 282 / 1 706 (75,15 %) | 1 270,11 (74,45 %) | 1,390 / 1,419 bits |

Le tassement à la coupe minimale existe **même sans ordre particulier** : à minuit le contrôle le prévoit à 0,21 point près. Le déplacement à 23 h ne change pas cette conclusion descriptive. Aucune fenêtre du lot n'utilise le repli à h12 faute de troisième contradiction ; la question est donc la saturation au bord inférieur, pas l'échec à détecter une clôture.

La probabilité que la troisième contradiction tombe en position j, conditionnellement à m contradictions parmi L heures, est C(j−1, 2) C(L−j, m−3) / C(L,m). L'énumération complète pour six emplacements vérifie la formule. On somme ensuite les probabilités après troncature des frontières. La distribution utilise le total du préfixe clos ; ce **n'est pas** une frontière que l'on peut émettre dès la troisième contradiction en cours de fenêtre à partir de cet oracle. L'entropie est celle de la distribution des frontières, pas une perte de classification. Pour une nouvelle règle dynamique, comparer sa distribution au témoin à densité égale avant de tester sa direction.

[Protocole avant analyse](./PROTOCOL.md), [script](./check.py), [histogrammes et empreintes](./metrics.json). Aucune cible, aucun score de marché calculé ni réserve consultée.
