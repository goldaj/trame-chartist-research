# D1-823 · TILEVERDICT

Une phrase doit couvrir chaque position échangée par des tuiles de deux (corps opposés) ou trois (mèches alternées). On essaie de fermer lorsqu’il n’y a plus qu’une seule **classe de première tuile**, alors que les deux étaient encore possibles au préfixe précédent. La fixture montre qu’en cinq positions la phrase se lit 2+3 ou 3+2, mais qu’à six positions elle doit commencer par une tuile de trois. Vérifié par énumération scalaire et par extension de préfixe ; le parseur n’ignore aucune position échangée.

| Découpage | Fermetures 2017–21 | TRAIN court | TRAIN long |
|---|---:|---:|---:|
| M1, disparition d’une ambiguïté attestée | 26 | 0 | 0 |
| M5, même règle | 122 | 7 | 16 |
| M1, première tuile unique sans ambiguïté préalable | 922 | 52 | 92 |
| M1, longueurs seules | 1 826 | 707 | 1 436 |

Le modèle principal **n’est pas ajusté**, même à M5 : 40 dates TRAIN sont nécessaires. La version entraînable sans exigence d’ambiguïté antérieure fait **51,555 %** en TRAIN long, et le témoin sans type fait **53,826 %**, sous **TWIN 54,521 %** (1 826 origines). Test d’une seule famille de pavage hétérogène, inscrite au registre pour la règle de première tuile unique réellement ajustée ; aucun crédit prédictif à la disparition d’ambiguïté. On ne peut pas remplacer les 0 exemples anciens M1 par les 26 vues en évaluation.

[Protocole préalable](PROTOCOL.md) · [Code](../../../research/token_grammar/tileverdict_d1_823.py) · [Métriques et empreintes](metrics.json). Deux répliques cohérentes. Données individuelles privées, réserve 2022–26 fermée.
