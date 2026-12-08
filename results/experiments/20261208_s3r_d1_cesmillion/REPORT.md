# D1-566 CESMILLION — les quatre titres en millions récupérés au millier près

Écarts d’effectifs nationaux CVS, exactement les deux dernières colonnes pertinentes du **même tableau B‑1**. Le résultat concorde à la fois avec la colonne de variation, l’arrondi du titre et la synthèse CES officielle datée du jour :

- **5 juin 2020** : +2 509 000 (titre +2,5 M). [Bulletin](https://www.bls.gov/news.release/archives/empsit_06052020.htm), [synthèse du jour](https://www.bls.gov/ces/publications/highlights/2020/current-employment-statistics-highlights-05-2020.pdf#page=2).
- **2 juillet** : +4 800 000 (+4,8 M). [Bulletin](https://www.bls.gov/news.release/archives/empsit_07022020.htm), [synthèse](https://www.bls.gov/ces/publications/highlights/2020/current-employment-statistics-highlights-06-2020.pdf#page=2).
- **7 août** : +1 763 000 (+1,8 M). [Bulletin](https://www.bls.gov/news.release/archives/empsit_08072020.htm), [synthèse](https://www.bls.gov/ces/publications/highlights/2020/current-employment-statistics-highlights-07-2020.pdf#page=2).
- **4 septembre** : +1 371 000 (+1,4 M). [Bulletin](https://www.bls.gov/news.release/archives/empsit_09042020.htm), [synthèse](https://www.bls.gov/ces/publications/highlights/2020/current-employment-statistics-highlights-08-2020.pdf#page=2).

Les quatre archives portent **aussi** une note de réémission du 23 septembre, ce que le rejet de format ne signalait pas. Les notes portent sur des tableaux d’enquête ménages par profession et non sur la table B‑1. La correspondance avec ces quatre synthèses portant la date d’origine corrobore la valeur au millier près ; ce n’est ni une mesure de réception à 8 h 30 ni une source statistique indépendante du BLS. Premier filtre d’analyse conservateur identique : 14 h UTC après marge horaire ; J+1 premier minuit suivant. Le chiffre vraiment corrigé du 8 mai reste exclu.

[Protocole préalable](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/cesmillion_d1.py). Le premier replay a arrêté sur la note de réémission ; sa portée a été vérifiée avant réexécution. Deux replays exacts : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar python -m research.token_grammar.cesmillion_d1` avec le cache CES. Le filtre historique n’est pas réécrit ; recalcul du support dans un autre cycle. Aucun marché, modèle ni réserve.
