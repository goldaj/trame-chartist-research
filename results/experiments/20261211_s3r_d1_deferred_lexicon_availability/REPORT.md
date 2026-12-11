# D1-1194 · Mots à date de disponibilité explicite

> **Rectification UTC 2026-12-11 :** score ci-dessous invalide à cause de l'agrégation des horaires de clôture. Score corrigé pour la comparaison principale : **53,470 %**. [Rejeu D1-1200](../20261211_valid_d1_close_clock_replay/REPORT.md).

[Protocole](PROTOCOL.md) · [Code partagé](../../../research/token_grammar/deferred_lexicon_availability_h1_1295.py). Port [H1-1295](../20261211_s3r_exotic_deferred_lexicon_availability/REPORT.md), sans nouvelle règle canonique. Journées UTC complètes, fin des entrées à t−2 jours, embargo 20 jours, précontrôle de minuit et deux calculs identiques. Les 1 826 origines sont éligibles dans toutes les politiques.

- **51,436 % contre 54,521 %** pour TWIN, Δ −3,085 points ; IC95 % apparié [−5,357;−0,799] points. Brier 0,249040 contre 0,247736. 365 décisions changées (19,99 %), sans amélioration.
- TRAIN lexical : 316 mots immédiats, 511 différés d'un jour, **79 différés de deux jours**. Cette dernière latence est réelle pour le lexique journalier, contrairement à l'ajustement horaire. Aucun mot rétrodatté dans une prédiction.
- Le témoin à paires fixes obtient 53,690 %, avec retard apparié 53,385 %, lexique court 53,360 %. Durée et âge seuls 54,317 % en modifiant huit décisions ; l'enrichissement des mots dégrade la précision équilibrée ici.

[Métriques](metrics.json). Réserve fermée ; aucun candidat promu.
