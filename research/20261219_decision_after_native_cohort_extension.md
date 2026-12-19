# TRAME : étapes suivantes après qualification de nouvelles dates
Décision du volet META, cycle de 03 h 09 Strasbourg. Pas de nouvel entraînement.

| Volet | Ce qui a changé | Règle pour la suite |
|---|---|---|
| H+1 | [T3 2018 natif](../results/experiments/20261219_h1_bitstamp_2018_q3_gate/REPORT.md), 2 207 étiquettes appariées, zéro divergence | Permet un rejeu historique verrouillé sur des dates différentes. Interdire toute sélection de variables ou seuils d’après le T3. Ne pas traiter CUT comme causal en 2018 sans preuve. |
| J+1 | [2015–2016 natifs](../results/experiments/20261219_d1_bitstamp_2015_2016_bridge/REPORT.md), 731 jours et raccord 2017 vérifié | Préférer un test de durée, référence d’apprentissage courte récente, ancienne de même taille et agrégée, comparées au même modèle sur mêmes jours. Ne pas attribuer automatiquement un écart à la seule taille. |
| Grammaire | [Ordre du premier seuil](../results/experiments/20261219_grammar_minute_first_passage_observability/REPORT.md) : 426 heures ambiguës sans ordre, 39 en sous-bougies de 5 min, 2 en minutes | Préserver le token inconnu. Tester la direction suivante par ajout du sens identifié à l’enveloppe seule, à masque, seuil et délais contrôlés. L'observabilité ne prouve pas l'anticipation. |
| Méthode | [Puissance d'un gain apparié](../results/experiments/20261219_meta_paired_gain_design/REPORT.md) : à J+1 et 5 % de bascules, vrai +1 point détecté dans ~33 % des cas hypothétiques indépendants | Ne pas transformer une absence de significativité en preuve de zéro, ni multiplier les variantes de routeur sur 731 jours pour obtenir un succès. |

L’[écart d'ouverture H+1](../results/experiments/20261219_h1_open_gap_decomposition/REPORT.md) ne bat pas le même signal retardé : pas de prochaine relance de cette famille. Les [horloges TIPS](../results/experiments/20261219_world_tips_auction_clock/REPORT.md) et [ADS](../results/experiments/20261219_world_ads_ragged_edge/REPORT.md) ont de nouvelles qualifications documentaires, mais pas de reçu horaire. La [voie BitMEX](../results/experiments/20261219_d1_bitmex_funding_gate/REPORT.md) reste fermée après HTTP 403 ; ne pas retenter en boucle.

Références gelées **55,31 % H+1 et 56,32 % J+1**. Pas de 60 % confirmé, réserve 2022–2026 fermée. Les nouvelles archives ne constituent pas en elles-mêmes une cohorte indépendante intacte.
