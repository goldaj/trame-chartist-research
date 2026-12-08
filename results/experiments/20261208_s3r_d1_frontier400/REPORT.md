# D1-400 FRONTIER400 — bilan de dix bras quotidiens récents
[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/frontier400_d1.py) · [Agrégats](metrics.json)

Les 400 cycles J+1 ne sont pas 400 grammaires uniques. Cet audit examine une tranche fixée à l'avance : D1-383 à D1-399, sept audits de source exclus et dix bras de prévision, sans choisir le meilleur témoin de chaque expérience. Dates, classes, seuil et référence TWIN concordent sur 1 826 jours.

- Au moins un bras diffère de TWIN sur **731 jours (40,03 %)**, mais les dix ne basculent jamais tous le même jour. Le recouvrement médian entre deux ensembles de changements est de 14,80 % de leur union.
- Parmi ces jours, un changement corrige TWIN sur **325 jours (17,80 % du total)** et le dégrade sur **406 (22,23 %)**. Ces catégories ne sont connues qu'après coup. Cela mesure une possibilité de complémentarité, pas une capacité à choisir le bon modèle.
- Deux bras dépassent nominalement TWIN (54,580 % contre 54,521 %), sans gain établi dans leurs rapports respectifs. Aucun ne s'approche de l'objectif 70 %.

Conclusion : la diversité est réelle et suffit à justifier un test de sélection sur plusieurs familles, mais les variations communes du marché et les labels rétroactifs n'en font pas un signal. Séparer qualification de la diversité et évaluation indépendante d'une règle de choix. Aucun entraînement nouveau, réserve 2022–26 fermée.

Rejouer en Python 3.12.16 avec les dix archives privées indiquées et le repère TWIN : `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/frontier400_d1.py`. Deux lectures exactes ; SHA-256 `9d5cdd5e2a0e9361e2482a45765fb130f9a8d2f97d4b66aa3dd1209ff50932b7`. Aucune décision individuelle publiée.
