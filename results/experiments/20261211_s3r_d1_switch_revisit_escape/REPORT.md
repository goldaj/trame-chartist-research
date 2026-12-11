# D1-1195 · Alternance revisite/échappée

> **Rectification UTC 2026-12-11 :** score ci-dessous invalide à cause de l'agrégation des horaires de clôture. Score corrigé pour la comparaison principale : **53,343 %**. [Rejeu D1-1200](../20261211_valid_d1_close_clock_replay/REPORT.md).

[Protocole](PROTOCOL.md) · [Code partagé](../../../research/token_grammar/switch_revisit_escape_h1_1296.py). Port [H1-1296](../20261211_s3r_exotic_switch_revisit_escape/REPORT.md), sans nouvelle règle canonique. Journées UTC complètes, fin des entrées à t−2 jours, embargo 20 jours, précontrôle de minuit et deux calculs identiques.

- **53,555 % contre TWIN 54,521 %**, Δ −0,965 point ; IC95 % apparié [−2,914;+0,861] points. Brier 0,247957 contre 0,247736. 313 décisions changées (17,14 %), sans gain.
- Règles à choix fixe : échappée 52,878 %, revisite 52,360 %. Autres témoins de TRAIN long : tirage au même mélange 52,572 %, alternance fixe 52,563 %, dernier token 53,470 %, durée et âge 53,478 %. Le choix par deux tokens fait mieux que les mécanismes simples testés de cette famille, mais reste en dessous de la référence.
- 499 fermetures contre 493 pour le tirage sans mémoire, 219 communes sur une union de 773 (28,33 %). Étendre à 2012 donne 53,640 %, insuffisant. Aucun candidat promu, réserve fermée.

[Métriques](metrics.json).
