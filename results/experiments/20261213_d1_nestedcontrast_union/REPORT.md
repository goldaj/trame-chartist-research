# D1 · Le menu complet des coupes emboîtées suffit-il ?

**Non avec les votes existants.** Sur 1 826 jours, les huit variantes D1-763 corrigent ensemble **41 erreurs distinctes** de TWIN (21 non-hausses et 20 hausses). Même un arbitre qui sait déjà quelle réponse choisir plafonne à **56,783 %**, contre 54,521 % pour TWIN. Il manquerait **au moins 55 nouvelles corrections parfaites** dans la classe la plus favorable ; un arbitre ne peut pas les inventer.

| Ensemble où les corrections sont permises | Fermetures distinctes | Erreurs TWIN accessibles | Borne généreuse |
|---|---:|---:|---:|
| M1 strict | 144 | 60 | 57,750 % |
| M5 strict | 153 | 75 | 58,623 % |
| M1 et M5 | 261 | 121 | 61,089 % |
| M1, M5 et contradiction M1 inverse | 332 | 160 | 63,216 % |
| Votes réellement disponibles dans les huit variantes, enveloppe seule incluse | — | 41 | 56,783 % |

Les deux dernières lignes ne sont pas un taux de conversion apparié : le menu réel inclut aussi l'enveloppe simple. Celle-ci apporte 7 et 10 réparations uniques dans ses variantes longue et courte ; aucune correction M5 n’est unique parmi ces huit sorties. Les trois masques ensemble ont de la place sur le papier, mais la géométrie seule ne donne pas les votes. On ferme la piste **arbitrage des huit sorties existantes**. Rouvrir seulement avec un signal distinct et une preuve qu'il répare des erreurs insuffisamment couvertes, pas en réajustant la même famille sur ce lot.

Deux répliques identiques ; tête, ensemble de dates et TWIN gelés. Aucun fit, prix ou résultat individuel publié. Réserve 2022–26 fermée. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Agrégats](metrics.json). Exécuter depuis la racine du checkout historique avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD:$PWD/deps:$PWD/research/token_grammar python <chemin-vers-replay.py>`.
