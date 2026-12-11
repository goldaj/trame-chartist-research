# D1-1191 · La paire précédente choisit la prochaine coupe

> **Rectification UTC 2026-12-11 :** score ci-dessous invalide à cause de l'agrégation des horaires de clôture. Score corrigé pour la comparaison principale : **54,275 %**. [Rejeu D1-1200](../20261211_valid_d1_close_clock_replay/REPORT.md).

[Protocole](PROTOCOL.md) · [Code partagé](../../../research/token_grammar/two_token_scheduled_bands_h1_1292.py). Port [H1-1292](../20261211_s3r_exotic_two_token_scheduled_bands/REPORT.md), sans nouvelle règle canonique. Journées UTC complètes, fin des entrées à t−2 jours, embargo 20 jours. Précontrôle de minuit sur trois dates et deux calculs identiques.

- **53,250 % contre 54,521 %** pour TWIN, Δ −1,271 point ; IC95 % apparié [−3,043;+0,619] point, Brier 0,248175 contre 0,247736. 265 décisions changées sur 1 826 (14,51 %), contrairement aux petites corrections locales, mais sans gain.
- Tirage sans mémoire aux fréquences TRAIN 54,335 %, coupe fixe 53,445 %, seuil statique 52,793 %, durée seule sur les coupes dynamiques 53,385 %. Historique 2015–16 donne 51,902 % ; extension 2012 donne 53,716 %, encore sous TWIN.
- 464 clôtures dynamiques et 468 pour le témoin sans mémoire, seulement 188 en commun sur 744 (Jaccard 25,27 %). La segmentation change réellement ; ce choix de seuils ne prédit pas mieux.

[Métriques](metrics.json). Réserve fermée ; aucun candidat promu.
