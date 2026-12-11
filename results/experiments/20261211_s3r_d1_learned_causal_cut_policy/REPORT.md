# D1-1198 · Apprendre quand changer la coupe suivante

> **Rectification UTC 2026-12-11 :** score ci-dessous invalide à cause de l'agrégation des horaires de clôture. Score corrigé pour la comparaison principale : **51,910 %**. [Rejeu D1-1200](../20261211_valid_d1_close_clock_replay/REPORT.md).

[Protocole](PROTOCOL.md) · [Code partagé](../../../research/token_grammar/learned_causal_cut_policy_h1_1299.py). Port [H1-1299](../20261211_s3r_exotic_learned_causal_cut_policy/REPORT.md), sans nouvelle règle canonique. Journées UTC complètes, fin des entrées à t−2 jours, embargo 20 jours, précontrôle de minuit et deux calculs identiques.

- Les blocs internes 2014/2015/2016 choisissent la politique **6** (53,360 % en moyenne sur le décodeur brut interne), contre 14 en horaire. Le placebo choisit 10, identique à la politique manuelle. L'échappée fixe est sélectionnée comme meilleur fixe dans TRAIN.
- Au lot exploratoire de 1 826 jours : **53,674 % contre 54,521 % pour TWIN**, Δ −0,847 point ; IC95 % apparié [−2,917;+1,213] points. Brier 0,247902 contre 0,247736. 314 décisions changées (17,20 %).
- La sélection apprise fait mieux que la politique manuelle/placebo (53,555 %) et le fixe choisi (52,878 %). Mais sur ses propres coupes, durée et âge seuls font **54,029 %**. Aucune avance sur la référence ; ne pas optimiser de nouveau sur MONITOR. Réserve fermée.

[Métriques](metrics.json).
