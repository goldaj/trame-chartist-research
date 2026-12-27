# Contre-exemple synthétique : courbure et arrondi

Préenregistrement [`97388198b70b09edee9cd5bd12ffc39f8768e790`](https://github.com/goldaj/trame-chartist-research/commit/97388198b70b09edee9cd5bd12ffc39f8768e790). 16 graines fixées, 4755 séances synthétiques par graine/scénario, 128 ajustements LAST (4 scénarios×2 cibles×16), 256 témoins fixes, deux rejeux exacts. Aucun marché, aucun prix réel et aucune réserve. Fixtures entières : courbe affine et translation, borne de résidu d'arrondi |K|≤5 dans les unités pondérées de K, donc |K/5|≤1 bp pour l'écart de courbure.

| Scénario | Cible | BA LAST moyenne | Min–max | Graines ≥60 % | REVERSE moyenne | Égalités | Accord avec vrai sens latent |
|---|---|---:|---|---:|---:|---:|---:|
| AFFINE-ROUND | K | 65.597 % | 63.898–68.298 % | 16/16 | 65.597 % | 33.607 % | non définie |
| AFFINE-ROUND | 10Y | 51.173 % | 49.368–53.391 % | 0/16 | 51.295 % | 24.504 % | 88.045 |
| SMALL-RAW | K | 49.991 % | 46.938–51.673 % | 0/16 | 50.030 % | 9.277 % | 100.000 |
| SMALL-RAW | 10Y | 50.516 % | 48.148–52.911 % | 0/16 | 50.439 % | 0.310 % | 100.000 |
| SMALL-ROUND | K | 65.536 % | 63.779–67.185 % | 16/16 | 65.536 % | 33.411 % | 53.002 |
| SMALL-ROUND | 10Y | 51.173 % | 49.368–53.391 % | 0/16 | 51.295 % | 24.504 % | 88.045 |
| LARGE-ROUND | K | 61.830 % | 59.797–63.050 % | 15/16 | 61.830 % | 29.731 % | 67.691 |
| LARGE-ROUND | 10Y | 51.173 % | 49.368–53.391 % | 0/16 | 51.295 % | 24.504 % | 88.045 |

**Contre-exemple :** une vraie courbe affine sans courbure du tout, après arrondi de chacune des trois maturités, génère un K apparent dont les variations suivantes sont prédites à **65,597 %** en moyenne (16/16 graines ≥60 %, minimum 63,898 %). Le vrai K latent est strictement nul : son sens équilibré est indéfini. Le 10 ans construit par les mêmes marches aléatoires atteint seulement 51,173 % en moyenne. La réversion de K apparent n'implique donc pas la prévisibilité du taux.

Avec petite courbure latente à innovations indépendantes, le K brut donne 49,991 % ; arrondi, 65,536 % (16/16), mais le sens arrondi n'est d'accord avec le sens latent que sur 53,002 % en moyenne. Une courbure latente plus variable réduit l'effet (61,830 %, 15/16). La règle LAST sélectionne REVERSE dans tous les cas de K arrondi ; ce n'est pas une victoire d'un algorithme complexe.

La série Treasury réelle publiée a présenté un K rétrospectif >60 % en brut avec le témoin LAST. Le contre-exemple synthétique ne démontre pas que l'arrondi est **la** cause sur le Treasury. Il démontre que cette observation **n'exige pas** de mécanisme économique prédictif et que la granularité de mesure est une hypothèse discriminante à vérifier. Il ne faut en aucun cas redéfinir la cible BTC ou sauter l'étape de qualification des millésimes. Un test analogue sur les symboles de courbe peut détecter une amélioration artificielle de cible et de granularité.

Reproduction : `node runner.js`. Les marches aléatoires ne sont pas un modèle ajusté du marché. Aucune promotion.
